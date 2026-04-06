"""
purge_general.py
----------------
Limpeza geral da cena Blender em três etapas:
  1. Remove meshes sem polígonos (objetos vazios).
  2. Remove duplicatas por nome (padrão `.001`, `.002`, etc.)
     quando o objeto base ainda existe na cena.
  3. Purga dados órfãos recursivamente (datablocks sem usuário).

Uso: cole no Text Editor do Blender e execute (Alt+R ou Run Script).
"""

import bpy
import re


def clean_scene():
    # 1. Meshes vazias
    empty = [
        o for o in bpy.data.objects
        if o.type == 'MESH' and len(o.data.polygons) == 0
    ]
    for o in empty:
        bpy.data.objects.remove(o, do_unlink=True)
    print(f"{len(empty)} mesh(es) vazia(s) removida(s).")

    # 2. Duplicatas por nome (sufixo .001, .002 …)
    pattern = re.compile(r'^(.+)\.\d{3}$')
    to_remove = []
    for o in bpy.data.objects:
        m = pattern.match(o.name)
        if m:
            base_name = m.group(1)
            if base_name in bpy.data.objects:
                to_remove.append(o)

    for o in to_remove:
        bpy.data.objects.remove(o, do_unlink=True)
    print(f"{len(to_remove)} duplicata(s) removida(s).")

    # 3. Órfãos (executado 3x para dependências encadeadas)
    for _ in range(3):
        bpy.ops.outliner.orphans_purge(
            do_local_ids=True, do_linked_ids=True, do_recursive=True
        )
    print("Cena limpa.")


clean_scene()
