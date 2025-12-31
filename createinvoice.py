from nicegui import ui
from navigation import navigation_overlay
from createlineitems import *

@ui.page('/invoices/create')
def create_invoice():
    navigation_overlay()

    with ui.card().classes("flex-grow"):
        with ui.row().classes("item-centre"):
            ui.icon("receipt_long", size="50px")
            ui.label("New Invoice").classes("text-xl font-bold").style("font-size: 35px")

        #Invoice Header details
        with ui.card().classes("flex-grow"):
            with ui.column().classes("w-full"):
                customer_name_input = ui.input(
                    placeholder = "Add a customer"
                ).classes("w-full").props('prefix="Customer Name:"')
                invoice_number_input = ui.input(
                    placeholder = "Leave empty for an auto-generated number"
                ).classes("w-full").props('prefix="Invoice #:"')
                po_number_input = ui.input(
                    placeholder = ""
                ).classes("w-full").props('prefix="Purchase Order #:"')

                with ui.row().classes('item-centre'):
                    invoice_date_input = ui.date_input(value = "2025-12-31").props('prefix="Invoice Date:"')
                    payment_term_select = ui.select(
                        ["Net 00", "Net 15", "Net 30", "Net 45", "Net 60", "Due on Receipt" ], value = "Net 30"
                    ).props('prefix="Payment Term:"')
                    due_date_input = ui.date_input(value = "2025-12-31").props('prefix="Due Date:"')

                sales_person_input = ui.input(
                    placeholder = "Add Salesperson"
                ).classes("w-full").props('prefix="Salesperson:"')

        #Invoice Details
        add_line_items()


        #Action Buttons
        with ui.row().classes("justify-end gap-2 q-mt-lg"):
            ui.button("Save and Send", icon="send").props("color=primary")
            ui.button("Print as PDF", icon="assignment").props("color=primary")
            ui.button("Save", icon="save").props("outline")
            ui.button("Clear", icon="refresh").props("outline")

#Adding Line items
