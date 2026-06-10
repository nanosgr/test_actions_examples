from odoo import models, fields


class TestActionsDemo(models.Model):
    _name = "test.actions.demo"
    _description = "Registro de Demo - Laboratorio de Acciones"

    name = fields.Char(string="Nombre", required=True)
    state = fields.Selection(
        [
            ("nuevo", "Nuevo"),
            ("procesado", "Procesado"),
            ("archivado", "Archivado"),
        ],
        default="nuevo",
        string="Estado",
    )
    notes = fields.Text(string="Notas")
    date = fields.Date(string="Fecha", default=fields.Date.today)

    def action_mark_processed(self):
        """
        TIPO 3 — ir.actions.server via método Python (type="object" en el botón).
        El método puede devolver cualquier tipo de acción; aquí devuelve
        un ir.actions.client con tag 'display_notification' para mostrar
        una notificación verde en pantalla sin recargar la vista.
        """
        self.write({"state": "procesado"})
        return {
            "type": "ir.actions.client",
            "tag": "display_notification",
            "params": {
                "message": "Registro marcado como Procesado correctamente.",
                "type": "success",
                "sticky": False,
            },
        }
