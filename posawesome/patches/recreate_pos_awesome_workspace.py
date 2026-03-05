import frappe

WORKSPACE_CANDIDATES = ("Hicom POS", "POS Awesome")


def execute():
    print("--- Starting patch to reset POS Awesome / Hicom POS workspace. ---")

    # If workspace variants exist, delete them. Migration will recreate from the JSON file.
    deleted_any = False
    for workspace_name in WORKSPACE_CANDIDATES:
        if not frappe.db.exists("Workspace", workspace_name):
            continue
        try:
            frappe.delete_doc("Workspace", workspace_name, force=1, ignore_permissions=True)
            frappe.db.commit()
            print(f"Successfully deleted workspace '{workspace_name}' to allow for a clean recreation.")
            deleted_any = True
        except Exception as e:
            print(f"Failed to delete workspace '{workspace_name}': {e}")
    if not deleted_any:
        print("Workspace variants not found, no deletion necessary.")

    # Clear the cache to ensure the recreated workspace is displayed correctly.
    frappe.clear_cache()
    print("--- Finished patch to reset POS Awesome / Hicom POS workspace. ---")
