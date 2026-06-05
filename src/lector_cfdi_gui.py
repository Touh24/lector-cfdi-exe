#!/usr/bin/env python3
"""
Lector de CFDI - SAT México
"""

import sys
import re
import os
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
from pathlib import Path
import threading

try:
    import pdfplumber
except ImportError:
    print("❌ Instala pdfplumber: pip install pdfplumber")
    sys.exit(1)


def limpiar_monto(texto_monto):
    limpio = re.sub(r'[^\d.]', '', texto_monto.replace(',', ''))
    try:
        return float(limpio)
    except ValueError:
        return 0.0


def extraer_comprobantes(texto):
    comprobantes = []
    bloques = re.split(r'(?=Folio Fiscal[:\s])', texto, flags=re.IGNORECASE)
    
    for bloque in bloques:
        if not bloque.strip() or 'Total' not in bloque:
            continue
        
        comp = {}
        
        m = re.search(r'Folio Fiscal[:\s]+([A-F0-9\-]{30,})', bloque, re.IGNORECASE)
        if m:
            comp['folio'] = m.group(1).strip()
        
        m = re.search(r'Total[:\s]+\$?([\d,\.]+)', bloque, re.IGNORECASE)
        if m:
            comp['total'] = limpiar_monto(m.group(1))
        
        m = re.search(r'Estado del Comprobante[:\s]+(\w+)', bloque, re.IGNORECASE)
        if m:
            comp['estado'] = m.group(1).strip().capitalize()
        
        if 'total' in comp and 'estado' in comp:
            comprobantes.append(comp)
    
    return comprobantes


def procesar_pdf(ruta):
    resultado = {'archivo': Path(ruta).name, 'comprobantes': []}
    try:
        with pdfplumber.open(ruta) as pdf:
            for pagina in pdf.pages:
                texto = pagina.extract_text()
                if texto:
                    resultado['comprobantes'].extend(extraer_comprobantes(texto))
    except Exception as e:
        resultado['error'] = str(e)
    return resultado


class CfdiApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Lector de CFDI - SAT México")
        self.root.geometry("900x600")
        self.root.configure(bg='#f0f0f0')
        
        self.archivos = []
        self.create_widgets()
    
    def create_widgets(self):
        main = tk.Frame(self.root, bg='#f0f0f0')
        main.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        titulo = tk.Label(main, text="📄 Lector de CFDI - SAT México", 
                         font=('Arial', 14, 'bold'), bg='#f0f0f0')
        titulo.pack(pady=10)
        
        btn_frame = tk.Frame(main, bg='#f0f0f0')
        btn_frame.pack(fill=tk.X, pady=10)
        
        self.btn_select = tk.Button(btn_frame, text="📁 Seleccionar PDFs", 
                                    command=self.seleccionar_archivos,
                                    bg='#2196F3', fg='white', padx=15, pady=5)
        self.btn_select.pack(side=tk.LEFT, padx=5)
        
        self.btn_folder = tk.Button(btn_frame, text="📂 Seleccionar Carpeta", 
                                    command=self.seleccionar_carpeta,
                                    bg='#2196F3', fg='white', padx=15, pady=5)
        self.btn_folder.pack(side=tk.LEFT, padx=5)
        
        self.btn_clear = tk.Button(btn_frame, text="🗑️ Limpiar", 
                                   command=self.limpiar_lista,
                                   bg='#f44336', fg='white', padx=15, pady=5)
        self.btn_clear.pack(side=tk.LEFT, padx=5)
        
        self.btn_process = tk.Button(btn_frame, text="🚀 Procesar", 
                                     command=self.procesar,
                                     bg='#4CAF50', fg='black', padx=15, pady=5,
                                     state=tk.NORMAL)
        self.btn_process.pack(side=tk.RIGHT, padx=5)
        
        list_frame = tk.LabelFrame(main, text="Archivos Seleccionados")
        list_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        scroll = tk.Scrollbar(list_frame)
        scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.lista = tk.Listbox(list_frame, yscrollcommand=scroll.set,
                                font=('Courier', 9), height=6)
        self.lista.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scroll.config(command=self.lista.yview)
        
        result_frame = tk.LabelFrame(main, text="Resultados")
        result_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        self.resultados = scrolledtext.ScrolledText(result_frame, wrap=tk.WORD,
                                                     font=('Courier', 9),
                                                     bg='#1e1e1e', fg='#d4d4d4')
        self.resultados.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        self.resultados.tag_config('verde', foreground='#4CAF50')
        self.resultados.tag_config('naranja', foreground='#FF9800', font=('Courier', 10, 'bold'))
        
        self.status = tk.Label(self.root, text="✅ Listo | Selecciona archivos PDF",
                               bd=1, relief=tk.SUNKEN, anchor=tk.W, bg='#ddd')
        self.status.pack(side=tk.BOTTOM, fill=tk.X)
    
    def seleccionar_archivos(self):
        archivos = filedialog.askopenfilenames(filetypes=[("PDF", "*.pdf")])
        if archivos:
            self.agregar_archivos(archivos)
    
    def seleccionar_carpeta(self):
        carpeta = filedialog.askdirectory()
        if carpeta:
            archivos = [str(p) for p in Path(carpeta).rglob('*.pdf')]
            if archivos:
                self.agregar_archivos(archivos)
                self.status.config(text=f"✅ Encontrados {len(archivos)} PDFs")
            else:
                messagebox.showwarning("Sin PDFs", "No hay PDFs en esa carpeta")
    
    def agregar_archivos(self, nuevos):
        agregados = 0
        for a in nuevos:
            if a not in self.archivos:
                self.archivos.append(a)
                self.lista.insert(tk.END, Path(a).name)
                agregados += 1
        if agregados:
            self.status.config(text=f"✅ {agregados} archivo(s) agregado(s)")
            self.btn_process.config(bg='#4CAF50', fg='black')
    
    def limpiar_lista(self):
        if messagebox.askyesno("Confirmar", "¿Limpiar toda la lista?"):
            self.archivos.clear()
            self.lista.delete(0, tk.END)
            self.resultados.delete(1.0, tk.END)
            self.status.config(text="📋 Lista limpiada")
            self.btn_process.config(bg='#cccccc', fg='black')
    
    def procesar(self):
        if not self.archivos:
            messagebox.showwarning("Sin archivos", "Selecciona archivos PDF primero")
            return
        
        self.btn_process.config(text="⏳ Procesando...", state=tk.DISABLED, bg='#cccccc')
        self.resultados.delete(1.0, tk.END)
        self.resultados.insert(tk.END, "🔄 Procesando archivos...\n\n")
        
        thread = threading.Thread(target=self._procesar_hilo)
        thread.daemon = True
        thread.start()
    
    def _procesar_hilo(self):
        vigentes = []
        total = 0.0
        
        for i, ruta in enumerate(self.archivos, 1):
            self.root.after(0, self.status.config, 
                           {'text': f"Procesando {i}/{len(self.archivos)}: {Path(ruta).name}"})
            res = procesar_pdf(ruta)
            for comp in res['comprobantes']:
                if comp.get('estado', '').lower() == 'vigente':
                    vigentes.append(comp)
                    total += comp.get('total', 0)
        
        self.root.after(0, self.mostrar_reporte, vigentes, total)
    
    def mostrar_reporte(self, vigentes, total):
        self.resultados.delete(1.0, tk.END)
        
        self.resultados.insert(tk.END, "═" * 60 + "\n", 'naranja')
        self.resultados.insert(tk.END, "  COMPROBANTES VIGENTES\n", 'naranja')
        self.resultados.insert(tk.END, "═" * 60 + "\n\n", 'naranja')
        
        if vigentes:
            for i, comp in enumerate(vigentes, 1):
                self.resultados.insert(tk.END, f"[{i}] Folio: {comp.get('folio', 'N/D')[:40]}...\n")
                self.resultados.insert(tk.END, f"    Total : ${comp.get('total', 0):>12,.2f}\n", 'verde')
                self.resultados.insert(tk.END, f"    Estado: {comp.get('estado', 'N/D')}\n\n")
            
            self.resultados.insert(tk.END, "─" * 60 + "\n")
            self.resultados.insert(tk.END, f"💰 TOTAL SUMADO: ${total:>15,.2f}\n", 'naranja')
            self.resultados.insert(tk.END, "─" * 60 + "\n")
        else:
            self.resultados.insert(tk.END, "⚠️ No se encontraron comprobantes VIGENTES\n")
        
        self.status.config(text=f"✅ Procesado. Total vigentes: ${total:,.2f}")
        self.btn_process.config(text="🚀 Procesar", state=tk.NORMAL)
        if self.archivos:
            self.btn_process.config(bg='#4CAF50', fg='black')


def main():
    root = tk.Tk()
    app = CfdiApp(root)
    root.mainloop()


if __name__ == '__main__':
    main()
