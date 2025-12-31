from nicegui import ui

@ui.page('/navigation')
def navigation_overlay():
    ui.page_title("Simple Invoicing")

    with ui.header(elevated = True).classes(replace='row items-centre') as header:
        ui.label('Simple Invoicing').classes('text-h3 font-semibold')
        with ui.row().classes('w-full text-sm text-white-400'):
            with ui.tabs() as tabs:
                with ui.link(target = '/home'):
                    ui.tab('Home','', icon = 'home').classes('text-white')
                with ui.link(target = '/invoices/create'):
                    ui.tab('Create Invoice').classes('text-white')
                with ui.link(target = '/invoices'):
                    ui.tab('View All Invoices').classes('text-white')
                with ui.link(target = '/invoices/overdue'):
                    ui.tab('Overdue Invoices').classes('text-white')


    with ui.footer(value = False) as footer:
        ui.label("Simple Invoicing")

    with ui.page_sticky(position ="bottom-right", x_offset = 20, y_offset = 20):
        ui.button(on_click = footer.toggle, icon = 'contact_support').props('fab')
