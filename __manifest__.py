{
    "name": "Laboratorio de Acciones de Odoo",
    "version": "18.0.1.0.0",
    "category": "Extra Tools",
    "summary": "Módulo educativo: demuestra los 5 tipos de acciones de Odoo en la práctica",
    "author": "Sebastian Rios",
    "license": "LGPL-3",
    "depends": ["mail"],
    "data": [
        "security/ir.model.access.csv",
        "report/test_actions_report_templates.xml",
        "views/test_actions_demo_views.xml",
        "views/actions.xml",
        "views/menus.xml",
    ],
    "installable": True,
    "auto_install": False,
}
