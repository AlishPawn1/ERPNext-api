# ERPNext System

A comprehensive Enterprise Resource Planning (ERP) solution built with ERPNext backend and modern Next.js frontend.

## 🚀 Live Demo

[**View Live Application →**](https://alishpawn1.github.io/ERPNext-api/)

## 📋 Overview

This project combines the power of ERPNext - a 100% open-source ERP system - with a modern React-based frontend to provide a complete business management solution. The system helps businesses streamline their operations across various departments including accounting, inventory, sales, purchasing, and human resources.

## 🏗️ Architecture

- **Backend**: ERPNext v15.19.1 (Frappe Framework)
- **Frontend**: Next.js 16 with React 19
- **Database**: MariaDB/MySQL
- **Containerization**: Docker Compose
- **UI Components**: Radix UI with Tailwind CSS
- **State Management**: TanStack Query (React Query)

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
- **ERPNext**: Enterprise resource planning framework
- **Frappe**: Full-stack web framework
- **Redis**: Caching and session management
- **MariaDB**: Primary database

### Frontend
- **Next.js**: React framework for production
- **TypeScript**: Type-safe development
- **Tailwind CSS**: Utility-first CSS framework
- **Radix UI**: Low-level UI primitives
- **React Hook Form**: Form handling with validation
- **Framer Motion**: Animation library
- **Axios**: HTTP client for API communication

## 🚀 Getting Started

### Prerequisites
- Docker and Docker Compose
- Node.js 18+ (for frontend development)
- Git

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
