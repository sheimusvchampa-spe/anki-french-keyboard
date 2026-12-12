// Copyright (c) 2026 Samuel Vargas
// SPDX-License-Identifier: AGPL-3.0-or-later

function alternarMayusculas() {
    const botones = document.querySelectorAll(".french-char");
    const shift = document.getElementById("french-shift");

    const mayusculas = shift.getAttribute("aria-pressed") === "false";

    botones.forEach(boton => {
        if (mayusculas) {
            boton.textContent = boton.textContent.trim().toUpperCase();
        } else {
            boton.textContent = boton.textContent.trim().toLowerCase();
        }
    });

    shift.setAttribute("aria-pressed", String(mayusculas));
}
function establecerVisibilidad(oculto) {
    const teclado = document.getElementById("french-keyboard");
    const boton = document.getElementById("french-toggle");

    teclado.hidden = oculto;

    if (oculto) {
        boton.textContent = "Mostrar teclado ▼";
    } else {
        boton.textContent = "Ocultar teclado ▲";
    }
}
function alternarTeclado() {
    const teclado = document.getElementById("french-keyboard");
    const oculto = !teclado.hidden;

    establecerVisibilidad(oculto);

    pycmd("french-keyboard:" + oculto);
}

function insertarCaracter(caracter) {
    const campo = document.getElementById("typeans");

    if (campo) {
        campo.setRangeText(
            caracter,
            campo.selectionStart,
            campo.selectionEnd,
            "end"
        );
        campo.focus();
        campo.dispatchEvent(new Event("input", { bubbles: true }));
    }
}
function configurarAtajos(atajos) {
    const campoRespuesta = document.getElementById("typeans");

    if (campoRespuesta) {
        campoRespuesta.addEventListener("keydown", function (event) {

            if (event.altKey && !event.ctrlKey && !event.metaKey) {

                const caracter = atajos[event.code];

                if (caracter) {
                    event.preventDefault();
                    event.stopPropagation();

                    if (event.shiftKey) {
                        insertarCaracter(caracter.toUpperCase());
                    } else {
                        insertarCaracter(caracter);
                    }
                }
            }
        });
    }
}