from nicegui import ui
import uuid  # We use this to give every row a unique ID


def add_line_items():
    # --- 1. Define State ---

    # We add a hidden 'id' field so we can safely identify rows even if names are identical
    column_defs = [
        # HIDDEN COLUMN: Needed for safe deletion
        {'field': 'id', 'hide': True},

        {'headerName': 'Item Details', 'field': 'item_detail_input', 'editable': True, 'checkboxSelection': True,
         'width': 350},
        {'headerName': 'Quantity', 'field': 'quantity_input', 'editable': True, 'width': 100},
        {'headerName': 'Price', 'field': 'price_input', 'editable': True, 'width': 100},
        {
            'headerName': 'GST/Tax %',
            'field': 'tax_input',
            'editable': True,
            'width': 150,
            'cellEditor': 'agSelectCellEditor',
            'cellEditorParams':{
                'values': ['0', '10']
            }
        },
        {
            'headerName': 'Amount',
            'field': 'line_amount',
            'editable': False,
            'width': 150,
            'valueGetter': '(Number(data.quantity_input) * Number(data.price_input) * (1 + Number(data.tax_input) / 100))'
        }
    ]


    # We give initial data unique IDs
    row_data = [
        {
            'id': str(uuid.uuid4()),
            'item_detail_input': 'Type an item',
            'quantity_input': 1,
            'price_input': 0,
            'tax_input': 'Select a Tax code',
            'line_amount': 0.00
        },
    ]

    # --- 2. Define Handlers ---

    def update_grid():
        grid.options['rowData'] = row_data
        grid.update()
        ui.notify('Item updated!')

    def handle_cell_change(e):
        # Sync edits: Find the row by ID and update it
        # (This is safer than relying on row index, which changes if you sort/filter)
        row_id = e.args['data']['id']
        col_id = e.args['colId']
        new_value = e.args['newValue']

        for row in row_data:
            if row['id'] == row_id:
                row[col_id] = new_value
                break

    def add_new_row():
        # Create a new row with a unique ID
        new_row = {
            'id': str(uuid.uuid4()),
            'item_detail_input': 'Type an item',
            'quantity_input': 1,
            'price_input': 0,
            'tax_input': 'Select a Tax code',
            'line_amount': 0.00
        }
        row_data.append(new_row)
        update_grid()

    async def delete_selected_rows():
        # 1. Ask the grid which rows are selected (requires await)
        rows_to_delete = await grid.get_selected_rows()

        if not rows_to_delete:
            ui.notify("No rows selected!", type='warning')
            return

        # 2. Get the IDs of the rows we want to remove
        ids_to_remove = [row['id'] for row in rows_to_delete]

        # 3. Filter our main data list to KEEP only rows that are NOT in the remove list
        # We use [:] to update the list in-place
        row_data[:] = [row for row in row_data if row['id'] not in ids_to_remove]

        ui.notify(f"Deleted {len(rows_to_delete)} row(s)")
        update_grid()

    # --- 3. Build the UI ---
    with ui.card().classes('w-full p-4'):
        ui.label('Line Item Table').classes('text-xl font-bold mb-4')

        grid = ui.aggrid({
            'columnDefs': column_defs,
            'rowData': row_data,
            'rowSelection': 'multiple',  # Allows selecting multiple rows
        }).classes('h-64')

        with ui.row().classes('items-center mb-4 gap-4'):
            ui.button('Add New Row', on_click=add_new_row, icon='add')
            ui.space()
            # We change this button to call the async delete function
            ui.button('Delete Selected Row', on_click=delete_selected_rows, color='negative', icon='delete')


        grid.on('cellValueChanged', handle_cell_change)