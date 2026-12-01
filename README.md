# Escob-design

Las skills de diseño de interfaces que uso con agentes de código (Claude Code, Codex, Grok, Gemini/Antigravity), más dos para que una web aparezca en buscadores y en las respuestas de las IA. El diseño sale de [Escob-stack](https://github.com/FrancoEscob/Escob-stack), sin lo que es de mi forma de trabajar (PRs, revisiones, navegador).

## Qué hay

La principal:
- `visual-cognitive-load`: diseñar, rediseñar, pulir y auditar pantallas para que se entiendan de un vistazo. Trae contrato de pantalla, pruebas por fila y una sonda que mide contraste, áreas táctiles y desbordes. Propia ([repo](https://github.com/FrancoEscob/visual-cognitive-load)).

Copiar un diseño que ya existe:
- `anydesign`: toma una captura, una web o un archivo de Figma y escribe un `design.md` con los tokens (colores, tipografía, espaciados), los componentes y notas para reconstruirlo tal cual. También copia un solo elemento (una barra de navegación, una tarjeta). De [uxKero](https://github.com/uxKero/anydesign), MIT. Sus scripts son opcionales; algunos piden paquetes de Python (Playwright para capturar webs, Pillow para sacar colores de una imagen), listados en `skills/anydesign/requirements.txt`.

Maquetas para mostrar:
- `stageshow`: interfaces falsas que parecen reales, con datos inventados y cursor animado, para landings o documentación. De [Benji Taylor](https://github.com/benjitaylor/skills). Su repo no declara licencia, así que no viene acá: el instalador la baja de su fuente.

Movimiento e interacción, de [Emil Kowalski](https://github.com/emilkowalski/skills) (MIT):
- `animate`: anima un elemento solo cuando ayuda a entender.
- `choreograph`: coordina varios elementos que se mueven juntos (entradas escalonadas, en cascada).
- `gestures`: paneles y tarjetas que se arrastran y siguen el dedo.
- `remove-animations`: saca las animaciones que sobran.
- `emil-design-eng`: detalles de interacción que no cubren las anteriores (tooltips, popovers, transiciones con clip-path).

Celular y pruebas, también de Emil Kowalski:
- `mobile-native`: arreglos para que una web se sienta nativa en el celular (hover pegado, `100dvh`, inputs de 16px, muesca).
- `break-ui`: prueba una pantalla con datos extremos (nombres larguísimos, cero elementos, emoji) y reporta lo que se rompe.

Accesibilidad, de [Addy Osmani](https://github.com/addyosmani/web-quality-skills) (MIT):
- `accessibility`: auditoría WCAG 2.2 sobre la página funcionando. Corre Lighthouse o axe, revisa cómo la lee un lector de pantalla, la recorre con el teclado, arregla el código y vuelve a medir.

Código, de [Vercel](https://github.com/vercel-labs/agent-skills) (MIT):
- `web-design-guidelines`: revisión rápida del código sin abrir la página (HTML semántico, ARIA, anillos de foco, formularios, formato de fechas y números). Para una auditoría de accesibilidad completa, `accessibility`.
- `vercel-composition-patterns`: componentes React prolijos, sin una prop booleana por cada variante.
- `vercel-react-view-transitions`: transiciones nativas de React 19 y Next.js con `<ViewTransition>`.

Cuál usar en cada caso y cuál gana si dos se contradicen está en [SKILL-SET.md](SKILL-SET.md).

Buscadores e IA (SEO, AEO, GEO):
- `openaeo`: auditoría de una vez para ver si ChatGPT, Claude, Gemini, Perplexity, Copilot y Google AI recomiendan tu producto frente a la competencia. Arma las preguntas que haría un cliente, puntúa menciones, citas y recomendaciones, encuentra lo que la IA dice mal de vos y ordena qué arreglar. A Claude le pregunta solo (una corrida de `claude -p` por pregunta); en las otras IA pegás las preguntas a mano. Deja todo en una carpeta `aeo/` donde la corras. De [Jam](https://github.com/wespreadjam/openaeo), MIT. Jam vende la versión automática y el reporte cierra con una nota suya marcada como publicidad; si le decís que no te interesa, la saca.
- `optimize-search-answers-agents` (SAGA): estrategia más amplia para que una persona, marca, negocio local, producto o API aparezca en buscadores, la IA lo describa bien y un agente pueda usarlo. Cubre SEO clásico, datos estructurados, contenido y medición. De [uxKero](https://github.com/uxKero/optimize-search-answers-agents), Apache-2.0.

Las siglas: SEO es aparecer arriba en la lista de resultados de Google. AEO es que la respuesta directa (de una IA o del recuadro de Google) te nombre o te use como fuente. GEO es casi lo mismo que AEO, dicho de las IA que redactan respuestas; mucha gente los usa como sinónimos.

## Instalar

Hace falta Git y Python 3.

```bash
git clone https://github.com/FrancoEscob/Escob-design.git
cd Escob-design
python3 scripts/instalar.py            # muestra qué va a hacer, sin tocar nada
python3 scripts/instalar.py --aplicar  # instala
```

En Windows, `py -3` en lugar de `python3`.

El instalador busca qué agentes tenés y enlaza cada skill en la carpeta que lee ese agente (`~/.claude/skills` para Claude Code, `~/.agents/skills` para Codex, Grok y Gemini). Son enlaces, no copias: un `git pull` en el repo actualiza todas. Si ya tenés una skill con el mismo nombre, no la pisa: te avisa y la deja como está. Después, reiniciá el agente.

## Actualizar las de terceros

```bash
python3 scripts/sync.py            # trae todas desde su fuente
python3 scripts/sync.py animate    # o solo algunas
```

De dónde sale cada una está en `sources.json`, y el commit exacto que se trajo en `sources.lock.json`. En algunas cambié solo la descripción (el texto que el agente lee para decidir cuándo usarla), para que no se pisen entre sí. El resto llega igual que en la fuente. Con `"excluir"` en `sources.json` se deja afuera lo que la skill no usa: de `anydesign` no se trae la carpeta `examples/` (2,7 MB de imágenes de muestra).

## Licencias

- Emil Kowalski, Addy Osmani (`accessibility`) y Jam (`openaeo`): MIT, textos en `licenses/`.
- uxKero: `anydesign` es MIT y `optimize-search-answers-agents` es Apache-2.0, textos en `licenses/`.
- Vercel: MIT, declarada en el encabezado de cada `SKILL.md` (su repo no trae un archivo LICENSE).
- Benji Taylor (`stageshow`): sin licencia declarada, por eso no se incluye y se baja al instalar.
- `visual-cognitive-load`: propia.
