# Bóveda SEGRD — fork de clientes

Este repositorio es el fork de la casa de **bitwarden/clients** para los
clientes de la **Bóveda SEGRD** (servidor propio en
https://vault.segrd.com). Lo visible para el usuario — nombre, iconos,
logos, textos y servidor por defecto — es SEGRD; el motor es el del
proyecto original, bajo su licencia (ver `LICENSE.txt` y ficheros de
licencia por aplicación, que se conservan intactos).

## Origen y pin

- Upstream: `bitwarden/clients` (remoto `upstream`).
- Fork: `jeturing/boveda-clientes` (remoto `origin`).
- Pin de esta historia: tag **`browser-v2026.10.1`** (commit
  `91214c3b97`), el tren de versión del cliente web 2026.10.1 que sirve
  nuestro servidor (Vaultwarden 1.37.5 en PCT 173).

## Qué cambia el rebranding (apps/browser)

Aplicado por `boveda-segrd/rebrand.py` (idempotente sobre el pin):

1. **Nombre**: «Bóveda SEGRD» en `extName`/`appName`/manifiestos
   (`short_name`, `default_title`, `author: Jeturing Inc.`,
   `homepage_url: https://segrd.com`).
2. **Iconos**: los 38 PNG de `apps/browser/src/images` (toolbar, locked,
   gray, beta, Safari, berry) se generan desde el **glifo de nodos
   oficial** de SEGRD — recorte gobernado (569,75,1007,513) del lockup
   `branding/logo-segrd-dark.png` del repo `jeturing/boveda-segrd`, el
   mismo criterio ya certificado en el cliente web propio. Nada se
   redibuja: las variantes gray/locked derivan del alfa del glifo
   oficial (locked añade una insignia de candado genérica).
3. **Logos**: `logo-dark@2x.png`/`logo-white@2x.png` del popup con el
   lockup oficial centrado en el lienzo 568x86; el SVG del login
   (`libs/assets/.../bitwarden-logo.icon.ts` y su variante beta) pasa a
   ser el lockup oficial vectorizado desde el propio asset, y
   `bitwarden-icon.ts` pasa a ser el glifo blanco sobre el azul SEGRD
   `#013599`. El QR de descarga apunta a https://vault.segrd.com.
4. **Servidor por defecto**: `PRODUCTION_REGIONS`
   (`libs/common/src/platform/services/default-environment.service.ts`)
   queda con una sola región — dominio `segrd.com`, clave `Region.US`
   para no alterar la maquinaria de región por defecto — con todas las
   URL en `https://vault.segrd.com` y el layout de servidor autoalojado
   (`/api`, `/identity`, `/icons`, `/notifications`). Una instalación
   nueva nace apuntando a la plataforma; el usuario aún puede cambiar a
   su propio servidor desde el selector de entorno (Self-hosted).
5. **Textos**: barrido de marca en los valores `message` de TODOS los
   locales de `apps/browser/src/_locales` (en/es curados a mano; resto,
   sustitución mecánica declarada, sin revisión lingüística) y en el
   copy de tienda `apps/browser/store/locales`. URLs visibles
   `bitwarden.com` en código de `apps/browser/src` y `libs/auth/src`
   pasan a `segrd.com`; la página de bienvenida tras instalar es
   https://vault.segrd.com.

### Restos internos declarados (no visibles)

- El feed de la lista de bloqueo de phishing sigue leyéndose de
  `assets.bitwarden.com` (`phishing-resources.ts`): es un feed de
  datos funcional, sin sustituto propio; no es texto visible.
- Identificadores internos del código (`@bitwarden/*`, nombres de
  clase y de fichero como `download-bitwarden.component.ts`), la
  carpeta `apps/browser/src/safari/` (app Safari, fuera de esta fase)
  y los iconos `import-*.icon.ts` (formatos de importación de terceros,
  referencia funcional) conservan el nombre del proyecto original.
- Los ficheros de licencia y atribución legal del upstream se
  conservan sin tocar, como exige su licencia.

## Reconstrucción

```bash
# Activos de marca (checkout hermano, canónico en Miami):
#   /root/App/boveda-segrd/branding/logo-segrd-{dark,white}.png
git checkout browser-v2026.10.1        # pin
python3 boveda-segrd/rebrand.py        # aplica el rebranding
npm ci                                 # raíz del monorepo
cd apps/browser && npm run dist:chrome # build de producción + zip
# Salida: apps/browser/build/ (extensión sin empaquetar)
#         apps/browser/dist/dist-chrome.zip (paquete de tienda)
```

## Actualización desde upstream

1. `git fetch upstream --tags`
2. Elegir el nuevo tag `browser-vAAAA.M.P` compatible con la versión
   del servidor desplegado y hacer checkout.
3. Reejecutar `python3 boveda-segrd/rebrand.py` (falla en voz alta si
   un ancla del parche desaparece: manifiestos, `PRODUCTION_REGIONS`,
   claves curadas de locales).
4. Reconstruir, repetir la cláusula conductual y el E2E contra
   vault.segrd.com antes de publicar nada.

## Fases

- **Fase 1 (esta historia)**: extensión de navegador (Chrome MV3).
- **Fase 2 (fichada, no construida)**: escritorio y móvil —
  ver `boveda-segrd/FASE-2-ESCRITORIO-MOVIL.md`.
