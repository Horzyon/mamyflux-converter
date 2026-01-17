import customtkinter as ctk

# Table de conversion en MF
conversion_table = {
    "MF": 1,
    "kMF": 10**3,
    "MMF": 10**6,
    "GMF": 10**9,
    "TMF": 10**12,
    "PMF": 10**15,
    "EMF": 10**18,
}

# Traductions
translations = {
    "fr": {
        "title": "⚡ Convertisseur MamyFlux",
        "subtitle": "Roblox Industrialist",
        "input_label": "Valeur à convertir",
        "placeholder": "Entrez une valeur...",
        "from": "De",
        "to": "Vers",
        "convert_btn": "CONVERTIR",
        "result_title": "Résultat",
        "result_default": "Entrez une valeur pour commencer",
        "error": "⚠️ Veuillez entrer une valeur numérique valide",
        "copyright": "© E.C - Créé pour Roblox Industrialist"
    },
    "en": {
        "title": "⚡ MamyFlux Converter",
        "subtitle": "Roblox Industrialist",
        "input_label": "Value to convert",
        "placeholder": "Enter a value...",
        "from": "From",
        "to": "To",
        "convert_btn": "CONVERT",
        "result_title": "Result",
        "result_default": "Enter a value to start",
        "error": "⚠️ Please enter a valid numeric value",
        "copyright": "© E.C - Made for Roblox Industrialist"
    }
}

class MamyFluxConverter(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Configuration de la fenêtre
        self.title("MamyFlux Converter")
        self.geometry("500x600")
        self.resizable(False, False)
        
        # Configuration du thème
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Langue par défaut
        self.current_lang = "fr"
        
        self.setup_ui()
    
    def change_language(self, lang_code):
        self.current_lang = lang_code
        self.update_texts()
    
    def update_texts(self):
        t = translations[self.current_lang]
        
        self.title_label.configure(text=t["title"])
        self.subtitle_label.configure(text=t["subtitle"])
        self.input_label.configure(text=t["input_label"])
        self.entry_value.configure(placeholder_text=t["placeholder"])
        self.from_label.configure(text=t["from"])
        self.to_label.configure(text=t["to"])
        self.convert_button.configure(text=t["convert_btn"])
        self.result_title.configure(text=t["result_title"])
        self.copyright_label.configure(text=t["copyright"])
        
        # Reset le résultat si c'est le message par défaut
        if "Enter" in self.label_result.cget("text") or "Entrez" in self.label_result.cget("text"):
            self.label_result.configure(text=t["result_default"])
    
    def setup_ui(self):
        t = translations[self.current_lang]
        
        # === HEADER ===
        header_frame = ctk.CTkFrame(self, fg_color="#1a1a2e", corner_radius=0)
        header_frame.pack(fill="x", pady=0)
        
        # Sélecteur de langue (en haut à droite)
        lang_frame = ctk.CTkFrame(header_frame, fg_color="transparent")
        lang_frame.pack(side="top", anchor="e", padx=20, pady=10)
        
        lang_label = ctk.CTkLabel(
            lang_frame,
            text="🌐",
            font=ctk.CTkFont(size=16)
        )
        lang_label.pack(side="left", padx=(0, 5))
        
        self.lang_selector = ctk.CTkSegmentedButton(
            lang_frame,
            values=["FR", "EN"],
            command=lambda val: self.change_language(val.lower()),
            width=120,
            height=28,
            corner_radius=8,
            fg_color="#2a2a3e",
            selected_color="#00d4ff",
            selected_hover_color="#00a8cc",
            unselected_color="#2a2a3e",
            unselected_hover_color="#3a3a4e"
        )
        self.lang_selector.set("FR")
        self.lang_selector.pack(side="left")
        
        # Titre principal
        self.title_label = ctk.CTkLabel(
            header_frame,
            text=t["title"],
            font=ctk.CTkFont(size=28, weight="bold"),
            text_color="#00d4ff"
        )
        self.title_label.pack(pady=(10, 10))
        
        self.subtitle_label = ctk.CTkLabel(
            header_frame,
            text=t["subtitle"],
            font=ctk.CTkFont(size=14),
            text_color="#888"
        )
        self.subtitle_label.pack(pady=(0, 15))
        
        # === MAIN CONTENT ===
        content_frame = ctk.CTkFrame(self, fg_color="transparent")
        content_frame.pack(fill="both", expand=True, padx=30, pady=20)
        
        # Entrée de valeur avec label
        self.input_label = ctk.CTkLabel(
            content_frame,
            text=t["input_label"],
            font=ctk.CTkFont(size=14, weight="bold"),
            anchor="w"
        )
        self.input_label.pack(fill="x", pady=(10, 5))
        
        self.entry_value = ctk.CTkEntry(
            content_frame,
            placeholder_text=t["placeholder"],
            height=45,
            font=ctk.CTkFont(size=16),
            corner_radius=10
        )
        self.entry_value.pack(fill="x", pady=(0, 20))
        self.entry_value.bind("<Return>", lambda e: self.convert())
        
        # Sélection des unités avec design card
        units_frame = ctk.CTkFrame(content_frame, fg_color="#2a2a3e", corner_radius=15)
        units_frame.pack(fill="x", pady=(0, 20))
        
        # FROM
        from_container = ctk.CTkFrame(units_frame, fg_color="transparent")
        from_container.pack(side="left", expand=True, padx=15, pady=15)
        
        self.from_label = ctk.CTkLabel(
            from_container,
            text=t["from"],
            font=ctk.CTkFont(size=12),
            text_color="#888"
        )
        self.from_label.pack(anchor="w", pady=(0, 5))
        
        self.combo_from = ctk.CTkOptionMenu(
            from_container,
            values=list(conversion_table.keys()),
            height=40,
            font=ctk.CTkFont(size=14),
            corner_radius=8,
            fg_color="#00d4ff",
            button_color="#00a8cc",
            button_hover_color="#0088aa",
            text_color="#000000"
        )
        self.combo_from.set("MF")
        self.combo_from.pack(fill="x")
        
        # Flèche
        arrow_label = ctk.CTkLabel(
            units_frame,
            text="→",
            font=ctk.CTkFont(size=24),
            text_color="#00d4ff"
        )
        arrow_label.pack(side="left", padx=5)
        
        # TO
        to_container = ctk.CTkFrame(units_frame, fg_color="transparent")
        to_container.pack(side="left", expand=True, padx=15, pady=15)
        
        self.to_label = ctk.CTkLabel(
            to_container,
            text=t["to"],
            font=ctk.CTkFont(size=12),
            text_color="#888"
        )
        self.to_label.pack(anchor="w", pady=(0, 5))
        
        self.combo_to = ctk.CTkOptionMenu(
            to_container,
            values=list(conversion_table.keys()),
            height=40,
            font=ctk.CTkFont(size=14),
            corner_radius=8,
            fg_color="#00d4ff",
            button_color="#00a8cc",
            button_hover_color="#0088aa",
            text_color="#000000"
        )
        self.combo_to.set("kMF")
        self.combo_to.pack(fill="x")
        
        # Bouton de conversion
        self.convert_button = ctk.CTkButton(
            content_frame,
            text=t["convert_btn"],
            command=self.convert,
            height=50,
            font=ctk.CTkFont(size=16, weight="bold"),
            corner_radius=12,
            fg_color="#00d4ff",
            hover_color="#00a8cc",
            text_color="#000000"
        )
        self.convert_button.pack(fill="x", pady=(0, 20))
        
        # Résultat
        result_frame = ctk.CTkFrame(content_frame, fg_color="#1a1a2e", corner_radius=15)
        result_frame.pack(fill="x", pady=(0, 10))
        
        self.result_title = ctk.CTkLabel(
            result_frame,
            text=t["result_title"],
            font=ctk.CTkFont(size=12),
            text_color="#888"
        )
        self.result_title.pack(pady=(15, 5))
        
        self.label_result = ctk.CTkLabel(
            result_frame,
            text=t["result_default"],
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color="#ffffff",
            wraplength=400
        )
        self.label_result.pack(pady=(0, 15), padx=20)
        
        # === FOOTER ===
        footer_frame = ctk.CTkFrame(self, fg_color="transparent", height=40)
        footer_frame.pack(side="bottom", fill="x", padx=20, pady=10)
        
        self.copyright_label = ctk.CTkLabel(
            footer_frame,
            text=t["copyright"],
            font=ctk.CTkFont(size=11),
            text_color="#555"
        )
        self.copyright_label.pack(side="right")
    
    def convert(self):
        t = translations[self.current_lang]
        try:
            value = float(self.entry_value.get())
            from_unit = self.combo_from.get()
            to_unit = self.combo_to.get()
            
            # Conversion
            value_in_mf = value * conversion_table[from_unit]
            result = value_in_mf / conversion_table[to_unit]
            
            # Formatage du résultat
            if result >= 1000:
                result_text = f"{result:,.2f}"
            else:
                result_text = f"{result:.10g}"
            
            self.label_result.configure(
                text=f"{value:g} {from_unit} = {result_text} {to_unit}",
                text_color="#00ff88"
            )
            
            # Animation du bouton (effet de succès)
            self.convert_button.configure(fg_color="#00ff88")
            self.after(200, lambda: self.convert_button.configure(fg_color="#00d4ff"))
            
        except ValueError:
            self.label_result.configure(
                text=t["error"],
                text_color="#ff4444"
            )
            
            # Animation du bouton (effet d'erreur)
            self.convert_button.configure(fg_color="#ff4444")
            self.after(200, lambda: self.convert_button.configure(fg_color="#00d4ff"))

if __name__ == "__main__":
    app = MamyFluxConverter()
    app.mainloop()
