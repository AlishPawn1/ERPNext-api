#!/usr/bin/env python3
"""
Generate a minimal OpenAPI 3.0 spec for Frappe DocTypes.
Usage:
  python3 scripts/generate_openapi.py --output openapi.json
  python3 scripts/generate_openapi.py --doctypes Item,Customer --output openapi_items.json

Note: This script must be run in an environment where `frappe` is importable
(e.g., inside a bench-managed virtualenv or the ERPNext site's environment).
"""
import argparse
import json
import sys
import os
from pathlib import Path


def build_spec(get_meta_func, get_all_func, doctypes=None):
    spec = {"openapi": "3.0.0", "info": {"title": "ERPNext DocTypes", "version": "1.0.0"}, "paths": {}}

    if doctypes is None:
        dt_list = get_all_func("DocType", pluck="name")
    else:
        dt_list = doctypes

    for dt in dt_list:
        try:
            meta = get_meta_func(dt)
        except Exception as e:
            # skip doctypes that error during metadata retrieval
            print(f"Warning: failed to load meta for {dt}: {e}", file=sys.stderr)
            continue

        # Build simple schema from fields
        properties = {}
        required = []
        for f in getattr(meta, "fields", []):
            fname = getattr(f, "fieldname", None) or getattr(f, "field_name", None) or f.get("fieldname")
            ftype = getattr(f, "fieldtype", None) or f.get("fieldtype")
            if not fname:
                continue
            # Map common Frappe field types to simple OpenAPI types
            if ftype in ("Int", "Float", "Currency", "Percent"):
                jtype = "number"
            elif ftype in ("Check",):
                jtype = "boolean"
            else:
                jtype = "string"

            properties[fname] = {"type": jtype, "x-fieldtype": ftype}
            if getattr(f, "reqd", False) or f.get("reqd"):
                required.append(fname)

        schema = {"type": "object", "properties": properties}
        if required:
            schema["required"] = required

        # minimal path definitions for resource endpoints
        path_base = f"/api/resource/{dt}"
        spec["paths"][path_base] = {
            "get": {
                "summary": f"List {dt}",
                "responses": {"200": {"description": "OK", "content": {"application/json": {"schema": {"type": "object"}}}}},
            },
            "post": {
                "summary": f"Create {dt}",
                "requestBody": {"content": {"application/json": {"schema": schema}}},
                "responses": {"201": {"description": "Created"}},
            },
        }

        # single resource CRUD by name/id
        path_item = f"/api/resource/{dt}/{{name}}"
        spec["paths"][path_item] = {
            "parameters": [{"name": "name", "in": "path", "required": True, "schema": {"type": "string"}}],
            "get": {"summary": f"Get {dt}", "responses": {"200": {"description": "OK"}}},
            "put": {"summary": f"Update {dt}", "requestBody": {"content": {"application/json": {"schema": schema}}}, "responses": {"200": {"description": "Updated"}}},
            "delete": {"summary": f"Delete {dt}", "responses": {"200": {"description": "Deleted"}}},
        }

    return spec


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", "-o", default="openapi.json", help="Output JSON file")
    parser.add_argument("--doctypes", "-d", help="Comma-separated list of doctypes to include (optional)")
    args = parser.parse_args()

    doctypes = None
    if args.doctypes:
        doctypes = [d.strip() for d in args.doctypes.split(",") if d.strip()]

    try:
        import frappe

        def get_meta(name):
            return frappe.get_meta(name)

        def get_all(dtype, pluck=None):
            return frappe.get_all(dtype, pluck=pluck)

        spec = build_spec(get_meta, get_all, doctypes)

    except Exception as e:
        print("Failed to import or use `frappe`. This script must be run inside a Frappe/bench environment.", file=sys.stderr)
        print("Error:", e, file=sys.stderr)
        print("Attempting filesystem-based DocType discovery as a fallback...", file=sys.stderr)

        # If doctypes weren't provided, try to discover them from the repo filesystem
        if not doctypes:
            try:
                import glob

                pattern = os.path.join("erpnext", "erpnext", "**", "doctype", "*")
                paths = glob.glob(pattern, recursive=True)

                # Build mapping from folder basename -> folder path
                folder_map = {}
                for p in paths:
                    if os.path.isdir(p):
                        folder_map[os.path.basename(p)] = p

                # Determine canonical DocType names by reading doctype JSON files when possible
                canonical_names = []
                canonical_to_path = {}

                for basename, folder in folder_map.items():
                    # try to find a JSON file describing the doctype
                    candidates = [os.path.join(folder, f"{basename}.json")] + glob.glob(os.path.join(folder, "*.json"))
                    found_name = None
                    for c in candidates:
                        try:
                            if not os.path.isfile(c):
                                continue
                            with open(c, "r", encoding="utf-8") as fh:
                                data = json.load(fh)
                            # The canonical DocType name is usually in the 'name' key
                            cand = data.get("name") or data.get("doctype") or data.get("title")
                            if cand:
                                found_name = cand
                                break
                        except Exception:
                            continue

                    if not found_name:
                        # fallback: convert folder basename to Title Case with spaces
                        found_name = basename.replace("_", " ").title()

                    canonical_names.append(found_name)
                    canonical_to_path[found_name] = folder

                doctypes = sorted(set(canonical_names))
                # attach canonical_to_path for later use by fake_get_meta
                dt_paths = canonical_to_path
                print(f"Discovered {len(doctypes)} doctypes from filesystem (canonical names)", file=sys.stderr)
            except Exception as ex:
                print("Filesystem discovery failed:", ex, file=sys.stderr)

        if not doctypes:
            print("No doctypes available to generate a spec. Provide --doctypes or run inside a bench env.", file=sys.stderr)
            sys.exit(2)

        # fallback: dt_paths should already be set to a mapping from canonical name -> folder path
        # If not present, attempt a simple rebuild (best-effort)
        try:
            dt_paths
        except NameError:
            dt_paths = {}
            try:
                import glob
                pattern = os.path.join("erpnext", "erpnext", "**", "doctype", "*")
                paths = glob.glob(pattern, recursive=True)
                for p in paths:
                    if os.path.isdir(p):
                        dt_paths[os.path.basename(p)] = p
            except Exception:
                dt_paths = {}

        def fake_get_meta(name):
            # name is the canonical DocType name (e.g., 'Item')
            fields = []
            # prepare a slugified folder name for fallbacks
            slug = name.replace(" ", "_").lower()
            path = dt_paths.get(name)

            # If path not found under canonical mapping, try to map from the slugified folder name
            if not path:
                path = dt_paths.get(slug)

            # also accept basenames in dt_paths: try a glob search for the slug folder
            if not path:
                possible = os.path.join("erpnext", "erpnext", "**", "doctype", slug)
                import glob
                matches = glob.glob(possible, recursive=True)
                if matches:
                    path = matches[0]

            if path:
                # look for <name>.json or any .json file describing the doctype
                import glob
                candidates = [os.path.join(path, f"{name}.json"), os.path.join(path, f"{slug}.json")] + glob.glob(os.path.join(path, "*.json"))

                for c in candidates:
                    try:
                        if not os.path.isfile(c):
                            continue
                        with open(c, "r", encoding="utf-8") as fh:
                            data = json.load(fh)
                        # Frappe doctype files often have a 'fields' list
                        flds = data.get("fields") or data.get("field") or []
                        for f in flds:
                            # normalize to dict-like with keys used in build_spec
                            ff = {}
                            ff["fieldname"] = f.get("fieldname") or f.get("name") or f.get("label")
                            ff["fieldtype"] = f.get("fieldtype") or f.get("type")
                            ff["reqd"] = f.get("reqd") or f.get("required") or False
                            if ff["fieldname"]:
                                fields.append(ff)
                        if fields:
                            break
                    except Exception:
                        continue

            class M:
                pass

            M.fields = fields
            return M()

        def fake_get_all(dtype, pluck=None):
            return list(doctypes)

        spec = build_spec(fake_get_meta, fake_get_all, doctypes)

    with open(args.output, "w", encoding="utf-8") as fh:
        json.dump(spec, fh, indent=2)

    print(f"Wrote OpenAPI spec to {args.output}")

    # Also generate one file per DocType in an output directory
    out_dir = Path(args.output).with_name(Path(args.output).stem + "_doctypes")
    out_dir.mkdir(parents=True, exist_ok=True)

    for dt in (doctypes or []):
        try:
            single_spec = build_spec(get_meta if 'frappe' in sys.modules else fake_get_meta, get_all if 'frappe' in sys.modules else fake_get_all, [dt])
        except Exception:
            # fallback to creating a minimal spec for the doctype
            single_spec = {"openapi": "3.0.0", "info": {"title": dt, "version": "1.0.0"}, "paths": {}}

        out_path = out_dir / f"{dt}.json"
        try:
            with open(out_path, "w", encoding="utf-8") as fh:
                json.dump(single_spec, fh, indent=2)
        except Exception as e:
            print(f"Failed to write {out_path}: {e}", file=sys.stderr)

    print(f"Wrote per-DocType OpenAPI files to {out_dir}")
