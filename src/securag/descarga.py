import httpx

URL_LISTADO = (
    "https://api.github.com/repos/OWASP/CheatSheetSeries/contents/cheatsheets"
)


def listar_documentos():
    respuesta = httpx.get(URL_LISTADO, timeout=10)
    respuesta.raise_for_status()

    documentos = []
    for archivo in respuesta.json():
        if archivo["type"] == "file" and archivo["name"].endswith(".md"):
            documentos.append(
                {"nombre": archivo["name"], "url": archivo["download_url"]}
            )
    return documentos


if __name__ == "__main__":
    documentos = listar_documentos()
    print("Documentos encontrados:", len(documentos))
    for documento in documentos[:3]:
        print(documento["nombre"], "->", documento["url"])
