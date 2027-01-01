source: 59c80d4d7e31
title: HTTPS automático con Caddy
keywords: caddy, https, ssl sertifikası, certificate, let's encrypt, güvenli site, tls
1. Instala Caddy desde los paquetes de Debian; su configuración es el Caddyfile.
2. Un bloque con el nombre de dominio del sitio y reverse_proxy al puerto local obtiene un certificado automáticamente.
3. El dominio debe apuntar a la dirección pública del router y los puertos 80 y 443 deben redirigirse a la Pi.
4. Revisa los registros con journalctl -u caddy si el certificado falla.
Pitfalls: Las conexiones de internet CGNAT no pueden recibir conexiones entrantes; el DNS aún no se ha actualizado.
