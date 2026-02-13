"""Centralized CSS styles for the Textual TUI application.

Extracted from the monolithic App class to follow Single Responsibility.
"""

APP_CSS = """
Screen {
    align: center middle;
}

.main_container {
    width: 80%;
    height: auto;
    border: solid green;
    padding: 2;
    align: center middle;
}

.tree_container {
    width: 80%;
    height: 80%;
    border: solid green;
    padding: 2;
    align: center middle;
}

DirectoryTree {
    height: 100%;
    border: solid blue;
}

.label {
    margin-bottom: 1;
    text-align: center;
    width: 100%;
}

#source_path, #dest_path {
    margin-bottom: 1;
}

.btn_container {
    align: center middle;
    margin-top: 1;
    height: auto;
}

Button {
    margin: 1;
}

DataTable {
    height: 10;
    border: solid blue;
}

SelectionList {
    height: 20;
    border: solid yellow;
}

.mapping_container {
    height: 60%;
    overflow-y: scroll;
    border: solid cyan;
    padding: 1;
}

.mapping_row {
    height: auto;
    margin-bottom: 1;
    align: left middle;
}

.map_label {
    width: 40%;
    text-align: right;
    padding-right: 2;
}

Select {
    width: 50%;
}

.action_container {
    height: auto;
    margin-top: 2;
    align: center middle;
}

#rows_per_file {
    width: 10;
}
"""
