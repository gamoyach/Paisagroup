# Manual: conectar tu dominio {{DOMINIO}} a tu sitio web

Para: {{TITULAR}} (titular del dominio en NIC Chile)
Sitio: {{MARCA}} · Fecha: {{FECHA}}

Tu sitio ya está publicado y puedes verlo en **{{URL_VERCEL}}**. Para que también abra en **{{DOMINIO}}**, el dominio tiene que apuntar al servicio donde está alojado el sitio (Vercel). Solo el titular del dominio puede hacer este cambio en NIC Chile, y toma unos 5 minutos.

## 1. Entrar a NIC Chile
1. Abre https://clientes.nic.cl e inicia sesión con la cuenta del titular ({{TITULAR}}).
2. En **Mis dominios**, haz clic en **{{DOMINIO}}**.

## 2. Cambiar los servidores de nombre
1. Busca la sección **Servidores de nombre (DNS)** y elige **Modificar**.
2. Borra los servidores que aparezcan y escribe exactamente estos dos:
   - `ns1.vercel-dns.com`
   - `ns2.vercel-dns.com`
3. Deja vacíos los campos de dirección IP, si los hay.
4. Guarda los cambios y confirma.

NIC Chile aplica el cambio en unos minutos, pero en algunos computadores puede tardar hasta 24 horas en verse.

## 3. Comprobar que quedó bien
1. Abre https://www.nic.cl/registry/Whois.do?d={{DOMINIO}}
2. En **Servidor de Nombre** deben aparecer `ns1.vercel-dns.com` y `ns2.vercel-dns.com`.
3. Abre https://{{DOMINIO}}: debe cargar tu sitio con el candado de conexión segura.

## 4. Si algo no funciona
- **El sitio no abre en {{DOMINIO}}, pero el paso 3.2 está bien:** avísanos. Puede faltar un ajuste del lado de Vercel; lo resolvemos nosotros y tú no tienes que tocar nada más en NIC Chile.
- **No puedes entrar a NIC Chile:** usa «¿Olvidaste tu contraseña?» con el correo del titular.
- **El dominio aparece vencido:** renuévalo en NIC Chile antes de seguir. Vence el {{VENCIMIENTO}}.

## Datos de tu sitio (guárdalos)
| | |
|---|---|
| Dominio | {{DOMINIO}} (vence el {{VENCIMIENTO}}; renovar en NIC Chile) |
| Servidores de nombre | ns1.vercel-dns.com · ns2.vercel-dns.com |
| Dirección provisoria | {{URL_VERCEL}} |
| Contacto para soporte | {{CONTACTO_SOPORTE}} |

No compartas tu contraseña de NIC Chile con nadie, tampoco con nosotros: este cambio lo haces tú.
