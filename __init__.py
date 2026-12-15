# Copyright (c) 2026 Samuel Vargas
# SPDX-License-Identifier: AGPL-3.0-or-later

from aqt import gui_hooks, mw
from pathlib import Path
import json

ruta = Path(__file__).parent
javascript = (ruta / "keyboard.js").read_text(encoding="utf-8")
plantilla = (ruta / "keyboard.html").read_text(encoding="utf-8")
estilos = (ruta / "keyboard.css").read_text(encoding="utf-8")
def obtener_configuracion():
    configuracion = mw.addonManager.getConfig(__name__)

    if not configuracion.get("migracion_1_1_0", False):
        atajos = configuracion["atajos"]

        if "l’" not in atajos.values():
            atajos.setdefault("KeyL", "l’")

        configuracion["migracion_1_1_0"] = True

        mw.addonManager.writeConfig(__name__, configuracion)

    return configuracion
def mostrar_teclado(html, card, context):

    if context == "reviewQuestion":

        caracteres = list("àâæçéèêëîïôœùûüÿ") + ["l’"]
        botones = ""

        for caracter in caracteres:

            botones += f"""
            <button type="button"
                    onmousedown="event.preventDefault()"
                    class="french-char"
                    onclick="insertarCaracter(this.textContent.trim())">
                {caracter}
            </button>
            """
        html += f"<style>{estilos}</style>"
        html += plantilla.replace("<!-- BOTONES -->", botones)

        configuracion = obtener_configuracion()
        atajos = json.dumps(configuracion["atajos"]).replace("<", "\\u003c")
        oculto = json.dumps(configuracion.get("teclado_oculto", False))
        html += f"<script>{javascript}\nconfigurarAtajos({atajos});\nestablecerVisibilidad({oculto});</script>"

    return html


gui_hooks.card_will_show.append(mostrar_teclado)


def guardar_visibilidad(handled, message, context):

    if handled[0] or context is not mw.reviewer:
        return handled

    if message in ("french-keyboard:true", "french-keyboard:false"):

        configuracion = mw.addonManager.getConfig(__name__)
        configuracion["teclado_oculto"] = message == "french-keyboard:true"

        mw.addonManager.writeConfig(__name__, configuracion)

        return (True, None)

    return handled


gui_hooks.webview_did_receive_js_message.append(guardar_visibilidad)