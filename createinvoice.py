from nicegui import ui
from navigation import navigation_overlay


#from navigation import navigations
@ui.page('/invoices/create')
def create_invoice():
    navigation_overlay()
    ui.label('Create Invoice').classes('text-h3 font-semibold')

    #Invoice Header
    ui.input("Customer Name:")
    ui.input("Invoice #")
    ui.date(value="")