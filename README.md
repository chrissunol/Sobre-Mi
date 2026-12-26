# Christian Suñol — Portafolio personal

Web estática de una sola página para presentar los servicios, proyectos y perfil
profesional de Christian Suñol bajo su marca personal SunolDev, vinculado a FourBox.

## Estructura

```text
Sobre-Mi/
├── index.html
├── assets/
│   ├── css/
│   │   ├── base.css
│   │   ├── hero.css
│   │   ├── projects.css
│   │   ├── sections.css
│   │   └── responsive.css
│   ├── js/
│   │   └── main.js
│   └── images/
├── scripts/
│   └── check_site.py
├── .gitignore
├── robots.txt
└── README.md
```

## Desarrollo local

No requiere Node.js, dependencias de npm ni compilación.

1. Abre la carpeta Sobre-Mi con Visual Studio Code.
2. Abre index.html directamente en el navegador, o ejecuta:

```powershell
python -m http.server 8000
```

3. Visita http://localhost:8000

## Personalización

- **index.html**: textos, proyectos, servicios, metadatos SEO y contacto.
- **base.css**: colores, tipografía, estilos globales, navegación y botones.
- **hero.css**: presentación inicial y tecnologías.
- **projects.css**: portafolio y tarjetas visuales.
- **sections.css**: servicios, sobre mí, contacto y pie de página.
- **responsive.css**: versión móvil, tablet y ajustes de accesibilidad.
- **main.js**: menú móvil, cierre con Escape y año del pie de página.
- **assets/images/**: christian-sunol.png, tarjeta-presentacion.png y espacio para futuras fotografías y capturas reales.

Las imágenes conceptuales de los proyectos se componen con HTML y CSS y
no son capturas reales. La tarjeta de presentación contiene los datos actualizados del titular.

## Validación

```powershell
python scripts/check_site.py
```

El script comprueba los archivos locales y enlaces internos. No comprueba
la disponibilidad de servicios externos.

## Publicación

El proyecto puede publicarse con GitHub Pages, Cloudflare Pages o cualquier
hosting estático. Usa la carpeta raíz como directorio de publicación; no hay
comando de compilación. index.html debe estar en el directorio publicado.
Los vínculos a GitHub, WhatsApp y correo funcionan sin un backend propio.
