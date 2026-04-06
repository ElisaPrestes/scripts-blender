"""
purge_overlapping_objects.py
----------------------------
Remove objetos MESH sobrepostos: mesmo mesh-data e mesma localização
(arredondada a 4 casas decimais) são tratados como duplicatas.

O primeiro objeto encontrado é mantido; os demais são removidos.

Parâmetro:
  threshold (float): precisão do arredondamento de localização.
                     Padrão: 0.0001

Uso: cole no Text Editor do Blender e execute (Alt+R ou Run Script).
"""

import bpy
from mathutils import Vector


def remove_overlapping_objects(threshold=0.0001):
    seen = {}
    to_remove = []

    for obj in bpy.data.objects:
        if obj.type != 'MESH':
            continue

        key = (
            obj.data.name,
            round(obj.location.x, 4),
            round(obj.location.y, 4),
            round(obj.location.z, 4),
        )

        if key in seen:
            to_remove.append(obj)
        else:
            seen[key] = obj

    for obj in to_remove:
        bpy.data.objects.remove(obj, do_unlink=True)

    print(f"{len(to_remove)} objeto(s) sobreposto(s) removido(s).")


remove_overlapping_objects()
