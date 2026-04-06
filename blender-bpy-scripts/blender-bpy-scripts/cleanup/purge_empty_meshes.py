"""
purge_empty_meshes.py
---------------------
Remove todos os objetos do tipo MESH que não possuem polígonos
(len(obj.data.polygons) == 0) — gerados frequentemente por imports
ou operações de modelagem que deixam objetos residuais na cena.

Uso: cole no Text Editor do Blender e execute (Alt+R ou Run Script).
"""

import bpy


def remove_empty_meshes():
    to_remove = [
        obj for obj in bpy.data.objects
        if obj.type == 'MESH' and len(obj.data.polygons) == 0
    ]

    for obj in to_remove:
        bpy.data.objects.remove(obj, do_unlink=True)

    print(f"{len(to_remove)} objeto(s) removido(s).")


remove_empty_meshes()
