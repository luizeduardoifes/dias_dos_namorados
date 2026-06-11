"""
Gerador de QR Code para a surpresa do Dia dos Namorados.
Execute este script DEPOIS de colocar seu app online (ex: Streamlit Cloud).
"""

import qrcode
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.moduledrawers.pil import RoundedModuleDrawer
from qrcode.image.styles.colormasks import RadialGradiantColorMask
from PIL import Image, ImageDraw, ImageFont
import io
import os

# ── COLOQUE AQUI A URL DO SEU APP DEPOIS DE PUBLICAR ──────────────────────────
# Exemplo Streamlit Cloud: https://seuapp.streamlit.app
# Para testar localmente use: http://localhost:8501
APP_URL = "https://SEU_APP_URL_AQUI.streamlit.app"
# ─────────────────────────────────────────────────────────────────────────────

def generate_valentine_qr(url: str, output_path: str = "qrcode_samira.png"):
    # QR com estilo arredondado e gradiente vermelho
    qr = qrcode.QRCode(
        version=3,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=12,
        border=3,
    )
    qr.add_data(url)
    qr.make(fit=True)

    qr_img = qr.make_image(
        image_factory=StyledPilImage,
        module_drawer=RoundedModuleDrawer(),
        color_mask=RadialGradiantColorMask(
            center_color=(200, 20, 60),
            edge_color=(120, 5, 30),
        )
    ).convert("RGBA")

    # ── Fundo escuro com bordas arredondadas ──────────────────────────────────
    qr_w, qr_h = qr_img.size
    padding = 40
    card_w = qr_w + padding * 2
    card_h = qr_h + padding * 2 + 90  # espaço para texto

    card = Image.new("RGBA", (card_w, card_h), (0, 0, 0, 0))
    bg = Image.new("RGBA", (card_w, card_h), (18, 5, 10, 255))

    # Bordas arredondadas no background
    mask = Image.new("L", (card_w, card_h), 0)
    draw_mask = ImageDraw.Draw(mask)
    draw_mask.rounded_rectangle([0, 0, card_w - 1, card_h - 1], radius=32, fill=255)

    card.paste(bg, mask=mask)

    # Borda vermelha suave
    border_draw = ImageDraw.Draw(card)
    border_draw.rounded_rectangle(
        [1, 1, card_w - 2, card_h - 2],
        radius=32,
        outline=(200, 40, 74, 180),
        width=2,
    )

    # Cola o QR no card
    card.paste(qr_img, (padding, padding), qr_img)

    # ── Texto abaixo do QR ────────────────────────────────────────────────────
    draw = ImageDraw.Draw(card)

    try:
        font_big   = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-BoldItalic.ttf", 22)
        font_small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 14)
    except OSError:
        font_big   = ImageFont.load_default()
        font_small = ImageFont.load_default()

    text1 = "❤️  Abra para mim, Samira  ❤️"
    text2 = "Feliz Dia dos Namorados 💕"

    # Centralizar texto 1
    bbox1 = draw.textbbox((0, 0), text1, font=font_big)
    tw1 = bbox1[2] - bbox1[0]
    draw.text(
        ((card_w - tw1) // 2, padding + qr_h + 14),
        text1, font=font_big, fill=(232, 48, 74, 255)
    )

    # Centralizar texto 2
    bbox2 = draw.textbbox((0, 0), text2, font=font_small)
    tw2 = bbox2[2] - bbox2[0]
    draw.text(
        ((card_w - tw2) // 2, padding + qr_h + 46),
        text2, font=font_small, fill=(200, 160, 170, 200)
    )

    card_rgb = card.convert("RGB")
    card_rgb.save(output_path, "PNG", quality=95)
    print(f"✅ QR Code salvo em: {output_path}")
    print(f"📱 URL codificada: {url}")
    return output_path

if __name__ == "__main__":
    if APP_URL == "https://SEU_APP_URL_AQUI.streamlit.app":
        print("⚠️  ATENÇÃO: Edite a variável APP_URL com a URL real do seu app!")
        print("   Depois execute: python gerar_qrcode.py")
    else:
        generate_valentine_qr(APP_URL)
