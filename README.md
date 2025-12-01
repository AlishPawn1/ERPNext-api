# ERPNext System

A comprehensive Enterprise Resource Planning (ERP) solution built with ERPNext backend and modern Next.js frontend.

## 🚀 Live Demo

[**View Live Application →**](https://alishpawn1.github.io/ERPNext-api/)

## 📋 Overview

This project combines the power of ERPNext - a 100% open-source ERP system - with a modern React-based frontend to provide a complete business management solution. The system helps businesses streamline their operations across various departments including accounting, inventory, sales, purchasing, and human resources.

## 🏗️ Architecture

- **Backend**: ERPNext v15.19.1 (Frappe Framework v15.x)
- **Frontend**: Next.js v16.0.4 with React v19.2.0
- **Database**: MariaDB 10.6+ / MySQL 8.0+
- **Cache & Queue**: Redis 6.2+
- **Containerization**: Docker Compose v2.0+
- **UI Components**: Radix UI v1.3+ with Tailwind CSS v3.4+
- **State Management**: TanStack Query v5.90+ (React Query)

## ✨ Features

- **Financial Management**: Complete accounting module with multi-currency support
- **Inventory Management**: Stock tracking, warehousing, and batch management
- **Sales & CRM**: Lead management, quotations, sales orders, and invoicing
- **Purchase Management**: Supplier management, purchase orders, and procurement
- **Human Resources**: Employee management, payroll, and attendance tracking
- **Manufacturing**: Production planning, BOM management, and work orders
- **Project Management**: Task tracking, time sheets, and project costing
- **Modern UI**: Responsive design with dark mode support
- **API Documentation**: Complete OpenAPI specification with doctypes

## 🛠️ Technologies

### Backend
- **ERPNext v15.19.1**: Enterprise resource planning framework
- **Frappe Framework**: Full-stack web framework (Python 3.8+)
- **Redis v6.2+**: Caching and session management
- **MariaDB 10.6+ / MySQL 8.0+**: Primary database

### Frontend
- **Next.js v16.0.4**: React framework for production
- **React v19.2.0**: UI library
- **TypeScript v5.x**: Type-safe development
- **Tailwind CSS v3.4+**: Utility-first CSS framework
- **Radix UI v1.3+**: Low-level UI primitives
- **React Hook Form v7.66+**: Form handling with validation
- **Framer Motion v12.x**: Animation library
- **Axios v1.13+**: HTTP client for API communication
- **TanStack Query v5.90+**: Server state management

## 🚀 Getting Started

### Prerequisites

#### Required Versions
- **Docker**: 20.10.0+ 
- **Docker Compose**: 2.0.0+
- **Node.js**: 18.17.0+ (LTS recommended)
- **npm**: 9.0.0+ or **yarn**: 1.22.0+
- **Git**: 2.25.0+

#### System Requirements
- **OS**: Linux, macOS, or Windows with WSL2
- **Memory**: 4GB RAM minimum (8GB recommended)
- **Storage**: 10GB free space minimum
- **Network**: Internet connection for downloading dependencies

### Quick Start

1. **Clone the repository**
   ```bash
   git clone https://github.com/AlishPawn1/ERPNext-api.git
   cd ERPSystem
   ```

2. **Start the services**
   ```bash
   docker compose up -d
   ```

3. **Install frontend dependencies**
   ```bash
   cd frontend-erpnext
   npm install
   ```

4. **Start the frontend development server**
   ```bash
   npm run dev
   ```

### Version Verification

Before starting, verify your installed versions:

```bash
# Check Docker version
docker --version

# Check Docker Compose version  
docker compose version

# Check Node.js version
node --version

# Check npm version
npm --version

# Check Git version
git --version
```

### Access Points

- **Frontend Application**: http://localhost:3000
- **ERPNext Backend**: http://localhost:8080
- **API Documentation**: Available in `/openapi_doctypes/`

## 📁 Project Structure

```
ERPSystem/
├── erpnext/                    # ERPNext backend application
├── frontend-erpnext/           # Next.js frontend application
├── openapi_doctypes/           # API documentation (JSON schemas)
├── scripts/                    # Utility scripts
├── docker-compose.yml          # Docker services configuration
└── openapi.json               # OpenAPI specification
```

## 🔧 Configuration

The system uses Docker Compose for orchestration with the following services:
- **Backend**: ERPNext application server
- **Database**: MariaDB for data persistence  
- **Redis**: Caching and queue management
- **Frontend**: Next.js development/production server

## 📚 API Documentation

Complete API documentation is available in the `openapi_doctypes/` directory, containing JSON schemas for all ERPNext doctypes including:
- Account management
- Asset tracking
- Project management
- Sales and purchase workflows
- HR and payroll systems

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is open-source and available under the MIT License.

## 🔗 Links

- [ERPNext Official Documentation](https://docs.erpnext.com/)
- [Frappe Framework](https://frappeframework.com/)
- [Next.js Documentation](https://nextjs.org/docs)
