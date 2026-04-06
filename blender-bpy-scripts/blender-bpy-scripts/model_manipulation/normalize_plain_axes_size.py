"""
normalize_plain_axes_size.py
----------------------------
Padroniza o tamanho de exibição (empty_display_size) de todos os
objetos Empty do tipo PLAIN_AXES para um valor uniforme.

Útil para manter consistência visual no Outliner/viewport quando
empties são usados como âncoras, pivôs ou helpers de cena.

Ajuste a variável `display_size` conforme a escala do seu projeto.
  Padrão: 0.1 (unidades Blender)

Uso: cole no Text Editor do Blender e execute (Alt+R ou Run Script).
"""

import bpy

DISPLAY_SIZE = 0.1  # alterar conforme a escala do projeto

updated = 0
for obj in bpy.data.objects:
    if obj.type == 'EMPTY' and obj.empty_display_type == 'PLAIN_AXES':
        obj.empty_display_size = DISPLAY_SIZE
        updated += 1

print(f"{updated} empty(ies) padronizado(s) para size={DISPLAY_SIZE}.")
