Invoice Management System

A Python-based application designed to streamline the creation, tracking, and management of professional invoices.
Features
1. Dashboard (Home Page)

    Centralized navigation hub for all application modules.

    Quick overview of system status.

2. Invoice Generation

    PDF Creation: Automatically generates professional PDF documents for clients.

    Data Persistence: Saves all invoice metadata, line items, and recipient details directly into the database.

3. Invoice Management

    Comprehensive Listing: View all historical and active invoices in a structured table.

    Status Control:

        Mark as Paid: Update invoice records to reflect completed transactions.

        Void Invoice: Cancel issued invoices while maintaining a record for audit purposes.

4. Accounts Receivable Tracking

    Overdue Invoices: A dedicated view to filter and identify invoices that have passed their due date, ensuring better cash flow management.

Tech Stack

    Language: Python

    Output Format: PDF

    Database: SQL (DataTables)

Project Structure

    Home/ - Navigation and dashboard logic.

    Create/ - PDF generation engine and database write operations.

    Manage/ - Logic for updating, voiding, and listing records.

    Tracking/ - Filtering logic for overdue status.

Usage

    Launch the application.

    Use the Create Invoice module to input client data and generate a PDF.

    Monitor the List of Invoices to track payment status.

    Check Overdue Invoices regularly for follow-ups.