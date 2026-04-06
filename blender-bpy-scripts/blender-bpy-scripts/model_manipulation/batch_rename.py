"""
batch_rename.py
---------------
Renomeia objetos em massa substituindo um prefixo/substring no nome.

Caso de uso original: converter nomes no formato `port_anchor_*`
para `port-anchor-*` (underscore → hífen), alinhando à convenção
de nomenclatura do projeto.

Para adaptar a outro padrão, altere as variáveis:
  OLD_PREFIX  → substring a ser substituída
  NEW_PREFIX  → substring substituta

Uso: cole no Text Editor do Blender e execute (Alt+R ou Run Script).
"""

import bpy

OLD_PREFIX = "port_anchor_"
NEW_PREFIX  = "port-anchor-"

renamed = 0
for obj in bpy.data.objects:
    if OLD_PREFIX in obj.name:
        obj.name = obj.name.replace(OLD_PREFIX, NEW_PREFIX)
        renamed += 1

print(f"{renamed} objeto(s) renomeado(s): '{OLD_PREFIX}' → '{NEW_PREFIX}'.")
