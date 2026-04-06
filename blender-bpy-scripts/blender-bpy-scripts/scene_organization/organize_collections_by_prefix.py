"""
organize_collections_by_prefix.py
----------------------------------
Move objetos da cena para coleções com base no prefixo do nome
(separador: underscore `_`).

O mapeamento padrão reflete a convenção do projeto Switch_24p:
  MAT_* → MAT_Assets
  LED_* → LED_Assets
  HW_*  → HW_Assets
  demais → Uncategorized

Para adaptar, edite o dicionário PREFIX_MAP e/ou FALLBACK.

As coleções são criadas automaticamente se não existirem e linkadas
diretamente na cena raiz (scene.collection).

Uso: cole no Text Editor do Blender e execute (Alt+R ou Run Script).
"""

import bpy

PREFIX_MAP = {
    "MAT": "MAT_Assets",
    "LED": "LED_Assets",
    "HW":  "HW_Assets",
}
FALLBACK = "Uncategorized"


def get_or_create_collection(name: str) -> bpy.types.Collection:
    if name in bpy.data.collections:
        return bpy.data.collections[name]
    col = bpy.data.collections.new(name)
    bpy.context.scene.collection.children.link(col)
    return col


def move_to_collection(obj: bpy.types.Object, target_col: bpy.types.Collection):
    for col in list(obj.users_collection):
        col.objects.unlink(obj)
    target_col.objects.link(obj)


moved = {}
for obj in bpy.data.objects:
    prefix = obj.name.split("_")[0] if "_" in obj.name else ""
    col_name = PREFIX_MAP.get(prefix, FALLBACK)
    col = get_or_create_collection(col_name)
    move_to_collection(obj, col)
    moved[col_name] = moved.get(col_name, 0) + 1

for col_name, count in moved.items():
    print(f"  {col_name}: {count} objeto(s)")
print("Organização por coleções concluída.")
