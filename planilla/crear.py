from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.comments import Comment

F="Arial"
H=Font(name=F,bold=True,color="FFFFFF",size=11); HF=PatternFill("solid",fgColor="22262B")
B=Font(name=F,size=10); BB=Font(name=F,size=10,bold=True)
IN=PatternFill("solid",fgColor="FFF4C2")      # celdas para editar
GR=PatternFill("solid",fgColor="F3F1EC")      # celdas que no se tocan
T=Font(name=F,size=16,bold=True); SUB=Font(name=F,size=10,italic=True,color="6F6A61")
thin=Side(style="thin",color="E1DACB"); BOX=Border(left=thin,right=thin,top=thin,bottom=thin)
wrap=Alignment(wrap_text=True,vertical="top")

wb=Workbook()

# ---------- Instrucciones ----------
ws=wb.active; ws.title="Instrucciones"
ws["A1"]="Planilla de tu tienda"; ws["A1"].font=T
ws["A2"]="Lo que cambies aquí aparece en tu tienda en unos minutos."; ws["A2"].font=SUB
filas=[
("Pestaña","Para qué sirve"),
("Productos","Tus productos: precios, stock, fotos y si se muestran o no. Es la que más vas a usar."),
("Configuración","Datos de tu negocio: nombre, WhatsApp, colores, comunas y opciones de entrega."),
("Costos (privado)","Tus costos y ganancias. NUNCA se publica: es solo para ti."),
("",""),
("Cómo hacer…",""),
("Cambiar un precio","En Productos, escribe el nuevo precio en la celda amarilla (solo números, sin $ ni puntos)."),
("Marcar sin stock","En la columna Disponible quita el ✓. El producto aparece como Agotado y no se puede pedir."),
("Ocultar un producto","En la columna Mostrar quita el ✓. Desaparece de la tienda sin borrarlo."),
("Agregar un producto","Copia una fila completa, pégala abajo y cambia los datos. Cada variante (aroma, talla, sabor) va en su propia fila."),
("Agregar una foto","Sube la foto a la carpeta de Drive de tu tienda, toca Compartir > Cualquier persona con el enlace, copia el link y pégalo en la columna Foto."),
("Quitar una foto","Borra el link de la columna Foto."),
("Precio único","Si no usas precios por cantidad, deja vacías las columnas de tramo 2 y 3: se usa el precio de 1 unidad."),
("",""),
("Colores","Amarillo = puedes editar.  Gris = no lo cambies (la tienda lo necesita así)."),
("Casillas ✓","Solo la primera vez en Google Sheets: selecciona las columnas Mostrar y Disponible de Productos y ve a Insertar > Casilla de verificación."),
("Importante","No cambies los nombres de las pestañas ni de las columnas, y no compartas esta planilla con permiso de edición."),
]
for i,(a,b) in enumerate(filas,start=4):
    ws.cell(i,1,a); ws.cell(i,2,b)
    ws.cell(i,1).font=BB if a else B; ws.cell(i,2).font=B; ws.cell(i,2).alignment=wrap
for c in (ws["A4"],ws["B4"],ws["A9"]): c.font=H; c.fill=HF
ws["B9"].fill=HF
ws["A18"].fill=IN
ws.column_dimensions["A"].width=24; ws.column_dimensions["B"].width=95

# ---------- Configuración ----------
cf=wb.create_sheet("Configuración")
cf.append(["Dato","Valor","Ayuda"])
conf=[
("Nombre del negocio","Arena de gatitos","Como aparece en la tienda."),
("WhatsApp de pedidos","56964351217","Código de país + número, sin + ni espacios."),
("Link del logo","","Link de Drive del logo (opcional)."),
("Color principal","#2E5130","Botones principales. Formato #RRGGBB."),
("Color de acento","#B8955A","Detalles, ahorro y destacados. Formato #RRGGBB."),
("Nombre de la variante","Aroma","Ej.: Aroma, Talla, Sabor, Tamaño, Color."),
("Usa precios por cantidad","Sí","Sí = muestra precios por tramo. No = precio único."),
("Tramo 2 desde (unidades)",2,"Desde cuántas unidades aplica el precio del tramo 2."),
("Tramo 3 desde (unidades)",5,"Desde cuántas unidades aplica el precio del tramo 3."),
("El tramo se calcula con","Total del pedido","Total del pedido = mezcla productos. Por producto = cada uno por separado."),
("Comunas de reparto","Quillota, La Calera, La Cruz","Separadas por coma."),
("Envío gratis en ruta","Sí","Sí o No."),
("Delivery express: precio",5000,"0 si no ofreces delivery express."),
("Delivery express: plazo","6 horas","Texto que ve el cliente."),
("Retiro en local","Sí","Sí o No."),
("Lugar de retiro","La Cruz","Comuna o dirección de retiro."),
("Pago","Al recibir","Texto que ve el cliente."),
("Mascota animada","Gatito","Gatito o Ninguna."),
]
for r in conf: cf.append(list(r))
for row in cf.iter_rows(min_row=2,max_row=cf.max_row):
    row[0].fill=GR; row[0].font=BB; row[1].fill=IN; row[1].font=B; row[2].font=SUB
    for c in row: c.border=BOX
for c in cf[1]: c.font=H; c.fill=HF
cf.column_dimensions["A"].width=30; cf.column_dimensions["B"].width=32; cf.column_dimensions["C"].width=70
cf.freeze_panes="A2"
for r in range(2,cf.max_row+1):
    if cf.cell(r,1).value in ("Delivery express: precio","Tramo 2 desde (unidades)","Tramo 3 desde (unidades)"):
        cf.cell(r,2).number_format="#,##0"
dvs=DataValidation(type="list",formula1='"Sí,No"',allow_blank=False); cf.add_data_validation(dvs)
for r in range(2,cf.max_row+1):
    if cf.cell(r,1).value in ("Usa precios por cantidad","Envío gratis en ruta","Retiro en local"): dvs.add(cf.cell(r,2))
dvm=DataValidation(type="list",formula1='"Gatito,Ninguna"'); cf.add_data_validation(dvm)
dvt=DataValidation(type="list",formula1='"Total del pedido,Por producto"'); cf.add_data_validation(dvt)
for r in range(2,cf.max_row+1):
    if cf.cell(r,1).value=="Mascota animada": dvm.add(cf.cell(r,2))
    if cf.cell(r,1).value=="El tramo se calcula con": dvt.add(cf.cell(r,2))

# ---------- Productos ----------
p=wb.create_sheet("Productos")
cols=["ID","Mostrar","Orden","Categoría","Producto","Descripción","Variante","Color variante","Precio 1 unidad","Precio tramo 2","Precio tramo 3","Disponible","Foto (link)"]
p.append(cols)
aromas=[("Lavanda","#9B87C9"),("Café","#8B5E3C"),("Manzana","#7DB54A"),("Talco de bebé","#F3C6D4"),("Limón","#F2D64B")]
o=1
for a,c in aromas:
    p.append([f"EASY-{a[:3].upper()}",True,1,"Arena","Easy Clean","Saco de 20 kg",a,c,17990,16500,15800,a=="Lavanda",""])
for a,c in aromas:
    p.append([f"TURBO-{a[:3].upper()}",True,2,"Arena","Turbo Clean","20 kg en 5 bolsas de 4 kg",a,c,15990,15000,14600,True,""])
n=p.max_row
for c in p[1]: c.font=H; c.fill=HF; c.alignment=Alignment(wrap_text=True,vertical="center")
p.row_dimensions[1].height=32
for r in range(2,n+1):
    for ci in range(1,len(cols)+1):
        cell=p.cell(r,ci); cell.font=B; cell.border=BOX
        cell.fill=GR if ci==1 else IN
    for ci in (9,10,11): p.cell(r,ci).number_format='"$"#,##0'
widths=[13,9,7,12,16,24,15,12,13,13,13,8,40]
for i,w in enumerate(widths,start=1): p.column_dimensions[chr(64+i)].width=w
p.freeze_panes="E2"
END=500
dsn=DataValidation(type="list",formula1='"Sí,No"',allow_blank=False,showErrorMessage=True,errorTitle="Valor no válido",error="Elige Sí o No.")
pass  # Mostrar y Disponible: casillas de verificación en Google Sheets
dnum=DataValidation(type="whole",operator="greaterThan",formula1="0",allow_blank=True,showErrorMessage=True,errorTitle="Precio no válido",error="Escribe solo números, sin $ ni puntos. Ej.: 17990")
p.add_data_validation(dnum); dnum.add(f"I2:K{END}")
dord=DataValidation(type="whole",operator="greaterThanOrEqual",formula1="1",allow_blank=True); p.add_data_validation(dord); dord.add(f"C2:C{END}")
p["A1"].comment=Comment("Código único de cada fila. Inventa uno corto y que no se repita (ej. EASY-LAV).","Tienda")
p["G1"].comment=Comment("Aroma, talla, sabor… según la pestaña Configuración. Una fila por variante.","Tienda")
p["J1"].comment=Comment("Opcional. Vacío = mismo precio que 1 unidad.","Tienda")
p["B1"].comment=Comment("✓ = se muestra en la tienda. Sin ✓ = oculto.","Tienda")
p["L1"].comment=Comment("✓ = se puede pedir. Sin ✓ = Agotado.","Tienda")
p["M1"].comment=Comment("Link de Drive compartido como 'Cualquier persona con el enlace'.","Tienda")

# ---------- Costos (privado) ----------
k=wb.create_sheet("Costos (privado)")
k["A1"]="Costos y ganancias: NO se publica"; k["A1"].font=Font(name=F,size=13,bold=True,color="B00020")
k["A2"]="IVA"; k["B2"]=0.19; k["B2"].number_format="0%"; k["B2"].fill=IN; k["A2"].font=BB
k["C2"]="Si no estás afecto a IVA, pon 0%."; k["C2"].font=SUB
hdr=["Producto","Costo con IVA","Precio 1 unidad","Ganancia real 1","Precio tramo 2","Ganancia real tramo 2","Precio tramo 3","Ganancia real tramo 3"]
for i,h in enumerate(hdr,start=1):
    c=k.cell(4,i,h); c.font=H; c.fill=HF; c.alignment=Alignment(wrap_text=True,vertical="center")
k.row_dimensions[4].height=32
for r,(prod,costo) in enumerate([("Easy Clean",12186),("Turbo Clean",11000)],start=5):
    k.cell(r,1,prod).fill=IN; k.cell(r,2,costo).fill=IN
    k.cell(r,3,f"=IFERROR(INDEX(Productos!$I:$I,MATCH($A{r},Productos!$E:$E,0)),\"\")")
    k.cell(r,4,f"=IF(C{r}=\"\",\"\",(C{r}-$B{r})/(1+$B$2))")
    k.cell(r,5,f"=IFERROR(IF(INDEX(Productos!$J:$J,MATCH($A{r},Productos!$E:$E,0))=\"\",C{r},INDEX(Productos!$J:$J,MATCH($A{r},Productos!$E:$E,0))),\"\")")
    k.cell(r,6,f"=IF(E{r}=\"\",\"\",(E{r}-$B{r})/(1+$B$2))")
    k.cell(r,7,f"=IFERROR(IF(INDEX(Productos!$K:$K,MATCH($A{r},Productos!$E:$E,0))=\"\",E{r},INDEX(Productos!$K:$K,MATCH($A{r},Productos!$E:$E,0))),\"\")")
    k.cell(r,8,f"=IF(G{r}=\"\",\"\",(G{r}-$B{r})/(1+$B$2))")
    for ci in range(1,9):
        c=k.cell(r,ci); c.font=B; c.border=BOX
        if ci>=2: c.number_format='"$"#,##0;-"$"#,##0;-'
    for ci in (3,5,7): k.cell(r,ci).font=Font(name=F,size=10,color="008000")
k["A8"]="Amarillo: escribe el nombre del producto (igual que en Productos) y tu costo con IVA. El resto se calcula solo."; k["A8"].font=SUB
k["A9"]="Ganancia real = (precio con IVA − costo con IVA) ÷ (1 + IVA). Fuente de los costos: datos entregados por el dueño."; k["A9"].font=SUB
for i,w in enumerate([18,14,14,14,14,16,14,16],start=1): k.column_dimensions[chr(64+i)].width=w
k.sheet_properties.tabColor="B00020"
wb.save("planilla-tienda-modelo.xlsx")
print("ok")

# ---------- Fotos ----------
from openpyxl.drawing.image import Image as XLImage
from openpyxl import load_workbook
wb=load_workbook("planilla-tienda-modelo.xlsx")
f=wb.create_sheet("Fotos",1)
f["A1"]="Cómo deben ser las fotos"; f["A1"].font=T
f["A2"]="Fotos parejas hacen que la tienda se vea profesional y cargue rápido."; f["A2"].font=SUB
sec=[
("Tamaño y forma",None),
("Forma","Vertical 4:5. Ideal: 1080 × 1350 píxeles (la misma medida de Instagram)."),
("Todas iguales","Todas las fotos con la misma forma. Mezclar cuadradas y alargadas se ve desordenado."),
("Margen","Producto al centro, con espacio alrededor (la línea punteada del ejemplo). La tienda recorta un poco los bordes."),
("Formato y peso",None),
("Formato","JPG o WebP. PNG solo si el fondo es transparente."),
("iPhone","Por defecto guarda en HEIC y muchos navegadores no lo muestran. Cámbialo en Ajustes > Cámara > Formatos > Más compatible."),
("Peso","Menos de 500 KB (máximo 1 MB). Si pesa más, achícala gratis en squoosh.app."),
("Cómo sacarla",None),
("Fondo","Liso y claro, el mismo para todos los productos."),
("Luz","Natural, de día, cerca de una ventana. Sin flash."),
("Producto","Limpio, sin arrugas ni etiquetas de precio."),
("Sin textos","No escribas precios ni textos en la foto: los precios cambian y la tienda ya los muestra."),
("Derechos","No uses fotos de internet ni de otras tiendas sin permiso."),
("Personas","Mejor sin caras de personas, y nunca de niños."),
("Orden en Drive",None),
("Nombre","Nombra cada foto igual que su ID. Ej.: EASY-LAV.jpg, TURBO-CAF.jpg."),
("Carpeta","Todas en una sola carpeta llamada Fotos tienda."),
("Compartir","Cada foto: Compartir > Cualquier persona con el enlace > Lector. Nunca Editor."),
("Revisar","Abre el link en una ventana de incógnito: si se ve la foto sin iniciar sesión, está bien."),
("Link","Pega el link normal de Drive en la columna Foto de Productos. La tienda lo convierte sola."),
("Repetir","Si varias variantes usan la misma foto, repite el mismo link en cada fila."),
("Cambiar o quitar",None),
("Cambiar","Sube la nueva foto y reemplaza el link en la columna Foto."),
("Quitar","Borra el link. Si quieres, borra también el archivo en Drive."),
("Sin foto","Si un producto no tiene foto, la tienda muestra un dibujo de reemplazo."),
]
r=4
for a,b in sec:
    if b is None:
        f.cell(r,1,a).font=H; f.cell(r,1).fill=HF; f.cell(r,2).fill=HF
    else:
        f.cell(r,1,a).font=BB; f.cell(r,2,b).font=B; f.cell(r,2).alignment=wrap
        for c in (f.cell(r,1),f.cell(r,2)): c.border=BOX
    r+=1
f.column_dimensions["A"].width=18; f.column_dimensions["B"].width=78
f["D3"]="Ejemplo"; f["D3"].font=BB
img=XLImage("ejemplo-fotos.jpg"); img.width=400; img.height=282; f.add_image(img,"D4")
wb.save("planilla-tienda-modelo.xlsx"); print("fotos ok")
