import tkinter as tk
from tkinter import ttk, messagebox
import ctypes

# --- MEJORA DE RESOLUCIÓN (Para que no se vea pixelado) ---
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception:
    try:
        ctypes.windll.user32.SetProcessDPIAware()
    except:
        pass

from database import Database
from logic import InventoryLogic

class NexusApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Nexus Inventory v1.0")
        self.root.geometry("1200x850")
        self.root.configure(bg="#F4F7FC") 

        self.db = Database()
        self.logic = InventoryLogic()
        
        # Colores del diseño
        self.color_sidebar = "#1A1A2E"   
        self.color_accent = "#6C63FF"    
        self.color_white = "#FFFFFF"     
        self.color_text = "#2D3436"      

        self.setup_ui()
        self.actualizar_dashboard()

    def setup_ui(self):
        # BARRA LATERAL
        self.sidebar = tk.Frame(self.root, bg=self.color_sidebar, width=260)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        tk.Label(self.sidebar, text="NEXUS", fg="white", bg=self.color_sidebar, 
                 font=("Century Gothic", 24, "bold"), pady=40).pack()

        self.btn_nav(self.sidebar, "📊 DASHBOARD", self.mostrar_home)
        self.btn_nav(self.sidebar, "📦 INVENTARIO", self.mostrar_home)
        self.btn_nav(self.sidebar, "⚠️ ALERTAS STOCK", self.mostrar_alertas)

        # CONTENEDOR PRINCIPAL
        self.content = tk.Frame(self.root, bg="#F4F7FC", padx=30, pady=20)
        self.content.pack(side="right", fill="both", expand=True)

        self.lbl_titulo = tk.Label(self.content, text="Panel de Control", 
                                  font=("Segoe UI", 22, "bold"), bg="#F4F7FC", fg=self.color_text)
        self.lbl_titulo.pack(anchor="w", pady=(0, 20))

        # TARJETAS DE RESUMEN
        cards_frame = tk.Frame(self.content, bg="#F4F7FC")
        cards_frame.pack(fill="x", pady=(0, 25))

        self.card_total = self.crear_tarjeta(cards_frame, "ITEMS TOTALES", "0", "#6C63FF")
        self.card_valor = self.crear_tarjeta(cards_frame, "VALOR TOTAL (COP)", "$ 0", "#00B894")
        self.card_alerta = self.crear_tarjeta(cards_frame, "STOCK CRÍTICO", "0", "#D63031")

        # PANEL DE TRABAJO
        self.bg_panel = tk.Frame(self.content, bg=self.color_white, bd=0)
        self.bg_panel.pack(fill="both", expand=True)

        # FORMULARIO
        form_frame = tk.Frame(self.bg_panel, bg=self.color_white, padx=30, pady=20)
        form_frame.pack(fill="x")

        self.inputs = {}
        campos = [("Nombre del Producto", "nombre"), ("Precio Unitario", "precio"), 
                  ("Cantidad Actual", "cantidad"), ("Stock Mínimo", "minimo")]

        for i, (label, key) in enumerate(campos):
            col = i % 2
            row = i // 2
            f_input = tk.Frame(form_frame, bg=self.color_white)
            f_input.grid(row=row, column=col, padx=15, pady=10, sticky="ew")
            tk.Label(f_input, text=label, bg=self.color_white, font=("Segoe UI", 9, "bold"), fg="#636E72").pack(anchor="w")
            ent = tk.Entry(f_input, font=("Segoe UI", 11), bg="#F8F9FA", relief="flat", highlightthickness=1, highlightbackground="#E0E0E0")
            ent.pack(fill="x", pady=5)
            self.inputs[key] = ent
        form_frame.columnconfigure((0, 1), weight=1)

        # BOTONES
        btn_frame = tk.Frame(self.bg_panel, bg=self.color_white, padx=30, pady=10)
        btn_frame.pack(fill="x")

        self.crear_boton(btn_frame, "AGREGAR PRODUCTO", self.color_accent, self.agregar)
        self.crear_boton(btn_frame, "ACTUALIZAR", "#00B894", self.actualizar)
        self.crear_boton(btn_frame, "ELIMINAR", "#D63031", self.eliminar)
        self.crear_boton(btn_frame, "LIMPIAR", "#B2BEC3", self.limpiar)

        # TABLA
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", background="#FFFFFF", fieldbackground="#FFFFFF", rowheight=40, font=("Segoe UI", 10), borderwidth=0)
        style.configure("Treeview.Heading", background="#F8F9FA", font=("Segoe UI", 10, "bold"), relief="flat", padding=10)

        self.tree = ttk.Treeview(self.bg_panel, columns=("ID", "Nom", "Pre", "Cant", "Min"), show="headings")
        for col, head in zip(("ID", "Nom", "Pre", "Cant", "Min"), ("ID", "PRODUCTO", "PRECIO (COP)", "STOCK", "MÍNIMO")):
            self.tree.heading(col, text=head)
            self.tree.column(col, anchor="center")
        self.tree.pack(fill="both", expand=True, padx=30, pady=20)
        self.tree.bind("<<TreeviewSelect>>", self.cargar_seleccion)

    def crear_tarjeta(self, master, titulo, valor, color_linea):
        card = tk.Frame(master, bg=self.color_white, padx=20, pady=15, highlightthickness=1, highlightbackground="#E0E0E0")
        card.pack(side="left", expand=True, fill="both", padx=10)
        linea = tk.Frame(card, bg=color_linea, height=4)
        linea.pack(side="top", fill="x", pady=(0, 10))
        tk.Label(card, text=titulo, bg=self.color_white, fg="#636E72", font=("Segoe UI", 8, "bold")).pack(anchor="w")
        lbl_val = tk.Label(card, text=valor, bg=self.color_white, fg=self.color_text, font=("Segoe UI", 16, "bold"))
        lbl_val.pack(anchor="w")
        return lbl_val

    def btn_nav(self, master, text, command):
        btn = tk.Button(master, text=text, font=("Segoe UI", 10, "bold"), fg="white", bg=self.color_sidebar,
                        relief="flat", activebackground=self.color_accent, activeforeground="white",
                        bd=0, pady=15, cursor="hand2", command=command)
        btn.pack(fill="x", padx=10, pady=5)

    def crear_boton(self, master, text, color, command):
        btn = tk.Button(master, text=text, bg=color, fg="white", font=("Segoe UI", 9, "bold"),
                        relief="flat", padx=25, pady=10, cursor="hand2", command=command)
        btn.pack(side="left", padx=5)

    def actualizar_dashboard(self, datos=None):
        for row in self.tree.get_children(): self.tree.delete(row)
        fuente = datos if datos is not None else self.db.consulta("SELECT * FROM productos")
        total_q, valor_v, bajos = 0, 0, 0
        for p in fuente:
            valor_v += p[2] * p[3]
            total_q += p[3]
            if p[3] <= p[4]: bajos += 1
            p_lista = list(p)
            p_lista[2] = self.logic.formato_cop(p[2])
            self.tree.insert("", "end", values=p_lista)
        self.card_total.config(text=str(total_q))
        self.card_valor.config(text=self.logic.formato_cop(valor_v))
        self.card_alerta.config(text=str(bajos))

    def agregar(self):
        n = self.logic.normalizar_nombre(self.inputs['nombre'].get())
        p, c, m = self.inputs['precio'].get(), self.inputs['cantidad'].get(), self.inputs['minimo'].get()
        valido, msj = self.logic.validar_campos(n, p, c, m)
        if valido:
            self.db.consulta("INSERT INTO productos VALUES (NULL,?,?,?,?)", (n, p, c, m))
            self.actualizar_dashboard()
            self.limpiar()
        else: messagebox.showwarning("Nexus", msj)

    def actualizar(self):
        sel = self.tree.focus()
        if not sel: return
        id_p = self.tree.item(sel)['values'][0]
        n = self.logic.normalizar_nombre(self.inputs['nombre'].get())
        p, c, m = self.inputs['precio'].get(), self.inputs['cantidad'].get(), self.inputs['minimo'].get()
        if self.logic.validar_campos(n, p, c, m)[0]:
            self.db.consulta("UPDATE productos SET nombre=?, precio=?, cantidad=?, stock_minimo=? WHERE id=?", (n, p, c, m, id_p))
            self.actualizar_dashboard()

    def eliminar(self):
        sel = self.tree.focus()
        if not sel: return
        id_p = self.tree.item(sel)['values'][0]
        if messagebox.askyesno("Nexus", "¿Eliminar producto?"):
            self.db.consulta("DELETE FROM productos WHERE id=?", (id_p,))
            self.actualizar_dashboard()
            self.limpiar()

    def cargar_seleccion(self, e):
        sel = self.tree.focus()
        if not sel: return
        v = self.tree.item(sel)['values']
        for i, k in enumerate(['nombre', 'precio', 'cantidad', 'minimo']):
            self.inputs[k].delete(0, tk.END)
            val = str(v[i+1]).replace("$ ", "").replace(".", "")
            self.inputs[k].insert(0, val)

    def limpiar(self):
        for ent in self.inputs.values(): ent.delete(0, tk.END)

    def mostrar_home(self):
        self.lbl_titulo.config(text="Panel de Control")
        self.actualizar_dashboard()

    def mostrar_alertas(self):
        self.lbl_titulo.config(text="⚠️ Alertas de Reposición")
        alertas = self.db.consulta("SELECT * FROM productos WHERE cantidad <= stock_minimo")
        self.actualizar_dashboard(datos=alertas)

if __name__ == "__main__":
    root = tk.Tk()
    app = NexusApp(root)
    root.mainloop()