"""
decimate_selected.py
--------------------
Aplica o modificador Decimate (COLLAPSE) em todos os objetos MESH
selecionados na viewport, com o ratio configurável.

Ajuste a variável `ratio` antes de executar:
  - 1.0  → sem redução
  - 0.5  → 50 % dos polígonos originais (padrão)
  - 0.1  → redução agressiva

O modificador é aplicado via `bpy.context.temp_override`, que é mais
robusto do que chamar bpy.ops diretamente sem contexto adequado.

Uso: cole no Text Editor do Blender, ajuste `ratio` e execute (Alt+R).
"""

import bpy

ratio = 0.5  # alterar valor aqui

selected_mesh_objects = [
    obj for obj in bpy.context.selected_objects
    if obj.type == 'MESH'
]

# Garante Object Mode antes de aplicar modificadores
bpy.ops.object.mode_set(mode='OBJECT')

for obj in selected_mesh_objects:
    bpy.context.view_layer.objects.active = obj
    mod = obj.modifiers.new(name="Decimate", type='DECIMATE')
    mod.decimate_type = 'COLLAPSE'
    mod.ratio = ratio

    with bpy.context.temp_override(object=obj):
        bpy.ops.object.modifier_apply(modifier=mod.name)

print(f"Decimate (ratio={ratio}) aplicado em {len(selected_mesh_objects)} objeto(s).")
