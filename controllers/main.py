from odoo import http
from odoo.http import request
import qrcode
from io import BytesIO

class QrCodeController(http.Controller):

    @http.route('/web/qrcode/download', type='http', auth='user')
    def download_qrcode(self, text=None, **kw):
        if not text:
            return request.not_found()

        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=4,
            border=5,
        )
        qr.add_data(f"Hi welcome back : {text}")
        qr.make(fit=True)

        img = qr.make_image()
        temp = BytesIO()
        img.save(temp, format="PNG")
        image_data = temp.getvalue()

        headers = [
            ('Content-Type', 'image/png'),
            ('Content-Disposition', f'attachment; filename="{text}.png"'),
        ]
        return request.make_response(image_data, headers)
