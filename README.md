# Escob-design

Las skills de diseño de interfaces que uso con agentes de código (Claude Code, Codex, Grok, Gemini/Antigravity). Es la parte de diseño de [Escob-stack](https://github.com/FrancoEscob/Escob-stack), sin lo que es de mi forma de trabajar (PRs, revisiones, navegador).

## Qué hay

La principal:
- `visual-cognitive-load`: diseñar, rediseñar, pulir y auditar pantallas para que se entiendan de un vistazo. Trae contrato de pantalla, pruebas por fila y una sonda que mide contraste, áreas táctiles y desbordes. Propia ([repo](https://github.com/FrancoEscob/visual-cognitive-load)).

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

Código, de [Vercel](https://github.com/vercel-labs/agent-skills) (MIT):
- `web-design-guidelines`: revisa el código por accesibilidad (foco, teclado, ARIA, contraste).
- `vercel-composition-patterns`: componentes React prolijos, sin una prop booleana por cada variante.
- `vercel-react-view-transitions`: transiciones nativas de React 19 y Next.js con `<ViewTransition>`.

Cuál usar en cada caso y cuál gana si dos se contradicen está en [SKILL-SET.md](SKILL-SET.md).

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

De dónde sale cada una está en `sources.json`, y el commit exacto que se trajo en `sources.lock.json`. En algunas cambié solo la descripción (el texto que el agente lee para decidir cuándo usarla), para que no se pisen entre sí. El resto llega igual que en la fuente.

## Licencias

- Emil Kowalski: MIT, texto en `licenses/`.
- Vercel: MIT, declarada en el encabezado de cada `SKILL.md` (su repo no trae un archivo LICENSE).
- Benji Taylor (`stageshow`): sin licencia declarada, por eso no se incluye y se baja al instalar.
- `visual-cognitive-load`: propia.
