# Autor: Marcelo Rodrigues
import customtkinter as ctk
import requests


# Configuração Visual
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

#Janel Principal
app= ctk.CTk()
app.title("Sistema Multifunções")
app.geometry("800x600")

# Frame menu (esquerda)
frame_menu = ctk.CTkFrame(app, width=200, fg_color="#c11c84")
frame_menu.pack(side="left", fill="y")

# Frame Conteudo
frame_conteudo = ctk.CTkFrame(app, width=200, fg_color="#ffffff")
frame_conteudo.pack(side="right", fill="both", expand=True)



# Botoes
ctk.CTkButton(frame_menu, text="juros Simples").pack(pady=10, padx=10)
ctk.CTkButton(frame_menu, text="juros composto").pack(pady=10, padx=10)
ctk.CTkButton(frame_menu, text="baixador de videos").pack(pady=10, padx=10)
ctk.CTkButton(frame_menu, text="buscador de cpf").pack(pady=10, padx=10)
ctk.CTkButton(frame_menu, text="buscador de cnpj").pack(pady=10, padx=10)
ctk.CTkButton(frame_menu, text="").pack(pady=10, padx=10)
# Loop
app.mainloop()

