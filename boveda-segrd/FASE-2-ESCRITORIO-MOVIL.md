# Fase 2 — Escritorio y móvil (FICHA, no construida)

**Estado**: fichada el 2026-12-15 como continuación de la fase 1
(extensión de navegador). No se construye sin orden expresa del dueño.

## Alcance

Mismo fork (`jeturing/boveda-clientes`), mismo pin por tren de versión
que el servidor desplegado, mismo rebranding gobernado:

| Cliente | Ruta en el repo | Distribución prevista |
|---|---|---|
| Escritorio (Windows/macOS/Linux) | `apps/desktop` | Instaladores firmados desde vault.segrd.com / segrd.com (firma de código: Windows EV y Apple Developer — decisión y credenciales del dueño) |
| Móvil iOS | `apps/mobile` (Ionic/Capacitor en este tren) | App Store bajo la cuenta de la casa (revisión de Apple) |
| Móvil Android | `apps/mobile` | Google Play bajo la cuenta de la casa + APK directo para despliegues gestionados |

## Rebranding a aplicar (por analogía con la fase 1)

1. Nombre «Bóveda SEGRD», iconos de app desde el glifo oficial (juego
   completo por plataforma: iconos adaptativos Android, AppIcon iOS,
   ico/icns de escritorio), splash y logos internos desde el lockup
   oficial.
2. Servidor por defecto: la misma `PRODUCTION_REGIONS` de la fase 1 ya
   vive en `libs/common` — escritorio y móvil heredan
   vault.segrd.com sin parche nuevo (verificar en E2E, no asumir).
3. Barrido de marca en los locales propios de cada app
   (`apps/desktop/src/locales`, `apps/mobile/src/locales`) con el mismo
   criterio: en/es curados, resto mecánico declarado.
4. Identificadores de paquete: escritorio (appId de Electron) y móvil
   (bundle id / applicationId) pasan al dominio de la casa
   (`com.segrd.boveda` o el que fije el dueño) — condición para publicar
   en tiendas sin colisión con la app oficial.

## Certificación por cliente (la misma puerta que la fase 1)

- Cláusula conductual: primera ejecución en aislamiento sin
  credenciales, registrando procesos/conexiones/ficheros.
- Escaneo estático de secretos.
- E2E contra vault.segrd.com: instalación limpia, acceso con cuenta de
  prueba de la plataforma, desbloqueo, sincronización y autocompletado
  (móvil/escritorio según el cliente).

## Decisiones que quedan para el dueño

- Firma de código de escritorio (certificado Windows EV, Apple
  Developer ID) — sin ella, los instaladores muestran avisos del SO.
- Cuentas de tienda (App Store / Google Play) y sus revisiones.
- Identificador de paquete definitivo por plataforma.
- Si el escritorio se ofrece también por las tiendas (Microsoft Store /
  Mac App Store) o solo por descarga directa gobernada.
