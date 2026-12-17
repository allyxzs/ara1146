# ARA 1146 · Guía de Salud Bucal

[English](README.md) · [Português](README.pt-BR.md) · **Español**

![ARA 1146 demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1146 logo" width="96" align="left">

**Palabras simples para una boca sana — un espejo de dentista que explica, nunca diagnostica.**

ARA 1146 explica la salud bucal en lenguaje simple: diez temas cotidianos (cepillado, hilo, flúor, sensibilidad, encías que sangran, dolor de muela, niños, brackets, boca seca, revisiones), cada uno con explicación tranquila, pasos prácticos, nivel honesto de urgencia y preguntas para tu dentista — en inglés, portugués y español. Local y privado, solo biblioteca estándar de Python.

<br clear="left">

![Captura de la interfaz](assets/print.png)

## Qué hace

- **10 temas en lenguaje simple** — cada uno escrito por completo en EN, PT y ES.
- **Pasos, sin alarmismo** — qué hacer en casa, qué observar, cuándo pedir cita.
- **Urgencia honesta (1–3)** — el dolor de muela se marca como 'acude pronto a un dentista'; la guía nunca diagnostica.
- **Preguntas para hacer** — cinco buenas preguntas para llevar a tu cita.
- **Página espejo de dentista** — toca un tema, léelo en el espejo, recibe la guía completa abajo.
- **Trilingüe** — interfaz EN predeterminada con selector PT/ES y preferencia guardada; CLI `--lang en|pt|es`.

![Gráfico generado por el agente](assets/grafico.svg)

## Ejemplo real (demo determinista)

```console
$ ./bin/ara1146 demo
ARA 1146 Oral Health Guide — demo (2026-12-17)
Topic: Bleeding gums · Urgency: 2/3 · Steps: 4
Gums that bleed when you brush or floss are often irritated by plaque. Keep cleaning gentl...
Questions to ask your dentist: 5
```

Analiza tus propios datos desde un archivo JSON (ver `exemplo/tema.json`):

```console
./bin/ara1146 guide exemplo/tema.json
```

## Cómo ejecutarlo

```console
./bin/ara1146 serve     # http://127.0.0.1:11460
./bin/ara1146 demo
./bin/ara1146 guide exemplo/tema.json
./bin/ara1146 grafico assets/grafico.svg
make check
```

El inglés es el idioma predeterminado de la interfaz; portugués y español están a un clic (selector EN/PT/ES, preferencia guardada en el navegador). La CLI acepta `--lang en|pt|es` donde imprime orientaciones.

## API

- `GET /` — interfaz web trilingüe (EN predeterminado, PT, ES)
- `GET /api/health` → `{"ok":true,"agente":"ara1146","porta":11460}`
- `GET /api/demo` — demo ficticia determinista en JSON
- `POST /api/guide` — {topic, lang, audience, concerns} → explicación, pasos, urgencia, preguntas

## Pruebas

Ejecuta `make check`: corre toda la suite (núcleo, health/demo HTTP, paridad del diccionario trilingüe — mismas claves en EN/PT/ES — y los tres README enlazados), regenera el gráfico y lo compara byte a byte, y ejecuta la demo y el archivo de ejemplo. Sin red.

## Privacidad

Local y privado por diseño: el servidor escucha solo en `127.0.0.1`, sin cuenta, sin telemetría, sin CDN y sin llamadas externas. Tus registros nunca salen de esta máquina; nada se guarda salvo que guardes el JSON tú mismo.

## Límites honestos

Esto es un compañero de organización/educación, **no es consejo médico ni un diagnóstico**. No puede examinarte, leer radiografías ni reemplazar a un dentista. **Dolor, hinchazón, fiebre, trauma, un diente roto o sangrado que no se detiene: acude pronto a un dentista** (urgencias si la hinchazón se extiende o cuesta respirar/tragar). Los umbrales aquí son heurísticas simples de reflexión, no reglas clínicas.

## Licencia

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
