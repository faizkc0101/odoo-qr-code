from odoo import models
import qrcode
import base64
from io import BytesIO


class QrCode(models.Model):
    _name = 'qr.code'

    def generator_qr_code(self, val):
        if not val:
            return False
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=4,
            border=5,)
        qr.add_data(f"Hi welcome back : {val}")
        qr.make(fit=True)
        img = qr.make_image()
        temp = BytesIO()
        img.save(temp, format="PNG")
        qr_image = base64.b64encode(temp.getvalue()).decode('utf-8')
        return qr_image

    def download_image(self, val, text):
        return {
            'type': 'ir.actions.act_url',
            'url': f'/web/qrcode/download?text={text}',
            'target': 'self',
        }


