# StockFlow Case Study Solution

## 📋 Overview

This repository contains my solution to the StockFlow inventory management system case study. The case study involves code review, database design, and API implementation for a B2B SaaS platform.

## 🗂️ Repository Structure
```
├── part1_code_review/          # Code review and debugging
├── part2_database_design/      # Database schema design
├── part3_api_implementation/   # API endpoint implementation
└── docs/                       # Full solution document
```

## 🎯 Case Study Parts

### Part 1: Code Review & Debugging
- Identified 6 critical issues in the product creation endpoint
- Fixed transaction management, validation, and security issues
- [View Details](./part1_code_review/)

### Part 2: Database Design
- Designed normalized database schema for multi-tenant SaaS
- Created tables for products, inventory, warehouses, suppliers, and sales
- [View Details](./part2_database_design/)

### Part 3: API Implementation
- Implemented low-stock alerts endpoint with sales velocity analysis
- Handled edge cases and optimized for performance
- [View Details](./part3_api_implementation/)

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- PostgreSQL 12+
- Flask
- SQLAlchemy

### Setup
```bash
# Clone the repository
git clone https://github.com/vijaypandav700/stockflow-case-study.git

# Install dependencies (if running locally)
pip install flask sqlalchemy psycopg2-binary

# Note: This is a case study solution, not a runnable application
```

## 📝 Key Learnings

1. **Transaction Management**: Using `flush()` before final commit to maintain data consistency
2. **Input Validation**: Essential for preventing security issues and bad data
3. **Database Indexing**: Proper indexes significantly improve query performance
4. **Business Logic**: Understanding domain requirements is as important as coding skills

## 🔍 Documentation

Full detailed solution with explanations available in [docs/case_study_solution.pdf](./docs/case_study_solution.pdf)

## 📧 Contact

Feel free to reach out if you have questions about my approach!

- Email: vijaypandav635@gmail.com
- LinkedIn: https://www.linkedin.com/in/vijay-pandav-0a11022b0
- GitHub: [@vijaypandav700](https://github.com/vijaypandav700)

---

*This case study was completed as part of the interview process. Time taken: 90 minutes.*