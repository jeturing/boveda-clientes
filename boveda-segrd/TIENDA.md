# Ficha de Chrome Web Store — Bóveda SEGRD (preparada, SIN publicar)

**Estado**: paquete y ficha listos; la publicación queda pendiente de la
palabra del dueño y de la cuenta de desarrollador de la casa (ver
«Qué falta para publicar»).

## Datos de la ficha

- **Nombre**: Bóveda SEGRD
- **Resumen (132 caracteres máx.)**:
  «Gestor de contraseñas y passkeys de SEGRD: tu bóveda cifrada de
  extremo a extremo, conectada a tu plataforma SEGRD.»
- **Categoría**: Productividad (secundaria: Seguridad, si la tienda la
  ofrece al publicar).
- **Idiomas de la ficha**: español (principal) e inglés.
- **Descripción larga (ES)**:

  > Bóveda SEGRD es el gestor de credenciales de la plataforma SEGRD.
  > Guarda tus inicios de sesión, passkeys, tarjetas, identidades y
  > notas en una bóveda cifrada de extremo a extremo: solo tú, con tu
  > contraseña maestra, puedes leer su contenido.
  >
  > La extensión nace conectada a tu servidor de bóveda SEGRD
  > (vault.segrd.com): rellena tus credenciales en los sitios que
  > visitas, genera contraseñas fuertes, guarda los inicios nuevos que
  > creas y sincroniza tu bóveda con el resto de tus dispositivos.
  > También puedes apuntarla a tu propio servidor desde el selector de
  > entorno.
  >
  > - Cifrado de extremo a extremo: el servidor guarda solo datos
  >   cifrados; tu contraseña maestra nunca sale de tu equipo.
  > - Acceso con la identidad de tu organización (inicio de sesión
  >   único) cuando tu administrador lo habilita.
  > - Generador de contraseñas y nombres de usuario.
  > - Compatibilidad con passkeys y llaves de seguridad.
  >
  > Bóveda SEGRD forma parte de SEGRD, la Plataforma Unificada de
  > Seguridad, Riesgo y Cumplimiento de Jeturing Inc.

- **Description (EN)**:

  > Bóveda SEGRD is the credential manager of the SEGRD platform. It
  > keeps your logins, passkeys, cards, identities and notes in an
  > end-to-end encrypted vault: only you, with your master password,
  > can read its contents.
  >
  > The extension ships connected to your SEGRD vault server
  > (vault.segrd.com): it fills your credentials on the sites you
  > visit, generates strong passwords, saves new logins as you create
  > them and syncs your vault across your devices. You can also point
  > it to your own server from the environment selector.
  >
  > - End-to-end encryption: the server stores only encrypted data;
  >   your master password never leaves your device.
  > - Sign-in with your organization's identity (single sign-on) when
  >   your administrator enables it.
  > - Password and username generator.
  > - Passkey and security-key support.
  >
  > Bóveda SEGRD is part of SEGRD, the Unified Security, Risk &
  > Compliance Platform by Jeturing Inc.

## Activos gráficos (en `boveda-segrd/tienda/` del repo)

Producidos en esta historia, compuestos desde la artwork oficial del
repo de la bóveda (lockup blanco oficial; isotipo recoloreado solo por
su canal alfa, jamás redibujado; negro de marca con el resplandor y la
franja del degradado firma de la Guía Jeturing):

- `icono-tienda-128.png` — icono de la ficha (glifo oficial, 128x128).
- `promo-pequena-440x280.png` — mosaico promocional pequeño.
- `marquee-1400x560.png` — marquesina.
- `boveda-segrd-logo.gif` — GIF animado con el logo oficial (fundido de
  entrada sobre negro de marca).

**Capturas de la interfaz (1280×800) — pendientes de la pasada humana.**
En el banco de pruebas disponible (Chromium headless sobre el host de
construcción, muy cargado) la ventana emergente no termina de pintar la
interfaz ni con el fork ni con el cliente oficial sin modificar
(experimento de control ejecutado: comportamiento idéntico; es un
límite del banco, no del fork). Las capturas de la ficha se toman en la
pasada humana sobre el paquete final: (1) pantalla de acceso con el
logo y el servidor vault.segrd.com, (2) bóveda desbloqueada,
(3) autocompletado en un formulario real, (4) generador. No se fabrica
ninguna captura.

## Vídeos (inventario y plan)

La ficha actual de la extensión original no usa vídeo promocional
propio en Chrome Web Store (el campo es opcional y enlaza a YouTube).
**Plan**: producir un vídeo de 30–45 s con la identidad SEGRD (captura
real de la extensión de la casa: instalación, acceso contra
vault.segrd.com, autocompletado y generador), subirlo al canal de la
casa y enlazarlo en la ficha al publicar. No se fabrica un vídeo de
sustitución en esta fase: queda inventariado como paso previo a la
publicación, no como entregable fingido.

## Permisos (justificación para la revisión de Google)

La extensión declara los permisos del manifiesto MV3 heredado del
proyecto original (activeTab, storage, tabs, scripting, contextMenus,
clipboardRead/Write, idle, alarms, offscreen, sidePanel, acceso a
sitios para autocompletado). Justificación única: gestor de
contraseñas — autocompletar y guardar credenciales en los sitios que
el usuario visita. Sin cambios respecto al cliente original.

## Qué falta para publicar (pasos del dueño / de la casa)

1. Cuenta de desarrollador de Chrome Web Store de la casa (registro
   único de Google, US$5) bajo la cuenta corporativa que fije el dueño.
2. Verificación de la identidad del editor y URL de política de
   privacidad pública de SEGRD para la ficha.
3. Palabra del dueño para enviar el paquete a revisión.
4. (Opcional) El vídeo promocional del plan anterior.
