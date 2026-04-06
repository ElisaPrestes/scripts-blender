# blender-bpy-scripts

Scripts Python (`bpy`) para automação de tarefas recorrentes no Blender.  
Desenvolvidos durante modelagem hard surface para geração de dados sintéticos.

---

## Estrutura

```
blender-bpy-scripts/
├── cleanup/
│   ├── purge_general.py                  # Limpeza completa da cena (3 etapas)
│   ├── purge_overlapping_objects.py      # Remove objetos sobrepostos por posição
│   └── purge_empty_meshes.py             # Remove meshes sem polígonos
├── model_manipulation/
│   ├── decimate_selected.py              # Aplica Decimate nos objetos selecionados
│   ├── batch_rename.py                   # Renomeação em massa por prefixo/substring
│   └── normalize_plain_axes_size.py      # Padroniza tamanho de empties Plain Axes
└── scene_organization/
    └── organize_collections_by_prefix.py # Move objetos para coleções por prefixo
```

---

## Scripts

###  ๋࣭ ⭑🗑๋࣭  cleanup

| Arquivo | Descrição |
|---|---|
| `purge_general.py` | Remove meshes vazias, duplicatas por nome (sufixo `.001`) e purga órfãos recursivamente |
| `purge_overlapping_objects.py` | Remove objetos MESH com mesmo mesh-data e mesma localização (sobrepostos) |
| `purge_empty_meshes.py` | Remove objetos MESH sem polígonos (`len(polygons) == 0`) |

### ✎෴ model_manipulation

| Arquivo | Descrição |
|---|---|
| `decimate_selected.py` | Aplica modificador Decimate (COLLAPSE) nos objetos selecionados com ratio configurável |
| `batch_rename.py` | Substitui substring em nomes de objetos em massa (ex: `port_anchor_` → `port-anchor-`) |
| `normalize_plain_axes_size.py` | Define `empty_display_size = 0.1` em todos os empties do tipo PLAIN_AXES |

### 🗀 scene_organization

| Arquivo | Descrição |
|---|---|
| `organize_collections_by_prefix.py` | Agrupa objetos em coleções (`MAT_Assets`, `LED_Assets`, `HW_Assets`) com base no prefixo do nome |

---

## Como usar

1. Abra o **Text Editor** no Blender
2. Cole o conteúdo do script desejado (ou abra o arquivo via *Open*)
3. Ajuste as variáveis configuráveis no topo do arquivo (quando houver)
4. Execute com **Alt+R** ou clique em **Run Script**

---

## Variáveis configuráveis

Cada script expõe suas configurações como variáveis no topo do arquivo:

```python
# decimate_selected.py
ratio = 0.5  # 0.0 → 1.0

# batch_rename.py
OLD_PREFIX = "port_anchor_"
NEW_PREFIX  = "port-anchor-"

# normalize_plain_axes_size.py
DISPLAY_SIZE = 0.1

# organize_collections_by_prefix.py
PREFIX_MAP = {
    "MAT": "MAT_Assets",
    "LED": "LED_Assets",
    "HW":  "HW_Assets",
}
FALLBACK = "Uncategorized"
```

---

## Contexto

Scripts criados durante modelagem de um switch 24 portas (`Switch_24p`) para
pipeline de geração de dados sintéticos com renderização headless e exportação
batch em `.glb`. Compatível com **Blender 3.x / 4.x**.
