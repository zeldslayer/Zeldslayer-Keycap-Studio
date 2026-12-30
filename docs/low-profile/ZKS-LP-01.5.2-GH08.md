# GH08 — Etiqueta anotada de la base 5f (instrucciones, no ejecutadas)

Decisión A ratificada: puerta pendiente hasta existencia y verificación remota de etiqueta Git auténtica, sin release. Nombre propuesto `zks-v2.7-5f-validated`. No autoriza inicio de 5g.1. Requiere clon local del repositorio público correcto y Git con permiso de push del titular. No solicitar ni pegar credenciales.

Desde la raíz de un clon Git del repositorio Zeldslayer-Keycap-Studio, PowerShell:

```powershell
$base = "06aabe3baf60de4aca23f69ba4714d2d60ad1c9a"
$tag = "zks-v2.7-5f-validated"
git remote -v
# STOP si origin no es zeldslayer/Zeldslayer-Keycap-Studio.
git fetch origin main --tags
if ($LASTEXITCODE -ne 0) { throw "Fetch fallido" }
$main = git rev-parse refs/remotes/origin/main
if ($LASTEXITCODE -ne 0 -or $main -ne $base) { throw "Main no coincide con la base 5f registrada; detener y conciliar" }
git cat-file -e "$base^{commit}"
if ($LASTEXITCODE -ne 0) { throw "Falta objeto commit 5f" }
# Comprobar que no existe tag remoto con ese nombre.
git ls-remote --exit-code --tags origin "refs/tags/$tag" "refs/tags/$tag^{}"
$remoteStatus = $LASTEXITCODE
if ($remoteStatus -eq 0) { throw "Tag remoto existente: no mover; verificar tipo y SHA pelado antes de cualquier acción" }
if ($remoteStatus -ne 2) { throw "No se pudo comprobar el tag remoto" }
git show-ref --verify --quiet "refs/tags/$tag"
$localStatus = $LASTEXITCODE
if ($localStatus -eq 0) { throw "Tag local existente: no sobrescribir; verificar tipo y destino antes de continuar" }
if ($localStatus -ne 1) { throw "No se pudo comprobar el tag local" }
git tag -a $tag $base -m "ZKS v2.7 5f reproducibly validated baseline; experimental, not a production release"
if ($LASTEXITCODE -ne 0) { throw "No se creó el tag local" }
$type = git cat-file -t "refs/tags/$tag"
$peeled = git rev-parse "refs/tags/$tag^{commit}"
if ($type -ne "tag" -or $peeled -ne $base) { throw "Tag local inesperado" }
git push origin "refs/tags/$tag"
if ($LASTEXITCODE -ne 0) { throw "Push fallido; GH08 sigue pendiente" }
git ls-remote --exit-code --tags origin "refs/tags/$tag" "refs/tags/$tag^{}"
if ($LASTEXITCODE -ne 0) { throw "No se pudo verificar el tag remoto" }
```

Última salida debe contener dos referencias: la de objeto tag (SHA diferente del commit) y la pelada `refs/tags/zks-v2.7-5f-validated^{}` cuyo SHA exacto es `06aabe3baf60de4aca23f69ba4714d2d60ad1c9a`. Si ya existe, no ejecutar creación/push; verificar el tag anotado por tipo y destino tras fetch y aportar las mismas dos referencias; si difiere, detener. No force, no push de todas las etiquetas, no release. La etiqueta en sí es mutable administrativamente; no sustituye al SHA inmutable ni a la evidencia de CI. Conservar los tres anclajes: SHA, manifiesto 79 archivos y CI #6. Aportar solo salida no sensible, sin credenciales o datos privados. Verificación posterior autorizada por separado; no marcar checklist por este documento.
