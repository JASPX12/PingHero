import requests



p200 = "https://www.google.com/"
p404 = "https://www.esta-pagina-no-existe-12345.com"
p505 =  "https://httpbin.org/status/500"

try:
    r = requests.get(p404)
    status = str(r.status_code) 
    match status:
        case "200":
            print("\033[32mla pagina esta en linea \033[0m")
        case "404":
            print("\033[31mla pagina no se encuentra \033[0m")
        case "500":
            print("\033[33mla pagina tiene un error interno\033[0m")
except:
    print("\033[31mError Critico:\033[0m no se pudo establecer coneccion con el servidor")
