"""Recette du projet de base, étape 3 : relevé de la ConceptCar d'UE 5.8 (lecture seule).

python -I tool/production/ue_python.py tool/production/recette/03_releve_conceptcar.py
Imprime un JSON : dimensions et pivot, Nanite, triangles, emplacements, paramètres de MI_CarPaint.
"""
import json

import unreal

sm = unreal.load_asset("/Game/ConceptCar/Car/SM_AutomotiveTP_Car")
boite = sm.get_bounding_box()
mel = unreal.MaterialEditingLibrary
peinture = unreal.load_asset("/Game/ConceptCar/Car/Assets/MI_CarPaint")

releve = {
    "bornes_min_cm": [round(boite.min.x, 1), round(boite.min.y, 1), round(boite.min.z, 1)],
    "bornes_max_cm": [round(boite.max.x, 1), round(boite.max.y, 1), round(boite.max.z, 1)],
    "dimensions_cm": [round(boite.max.x - boite.min.x, 1), round(boite.max.y - boite.min.y, 1), round(boite.max.z - boite.min.z, 1)],
    "nanite": sm.get_editor_property("nanite_settings").enabled,
    "triangles_lod0": sm.get_num_triangles(0),
    "lods": sm.get_num_lods(),
    "emplacements": [
        {"nom": str(m.material_slot_name), "materiau": m.material_interface.get_path_name() if m.material_interface else None}
        for m in sm.static_materials
    ],
    "mi_carpaint": {
        "parent": peinture.get_editor_property("parent").get_path_name(),
        "vecteurs": {str(n): str(mel.get_material_instance_vector_parameter_value(peinture, n))
                     for n in mel.get_vector_parameter_names(peinture.get_editor_property("parent"))},
        "scalaires": {str(n): round(mel.get_material_instance_scalar_parameter_value(peinture, n), 3)
                      for n in mel.get_scalar_parameter_names(peinture.get_editor_property("parent"))},
    },
}
for chemin in ("/Game/ConceptCar/Car/Assets/M_Glass",):
    m = unreal.load_asset(chemin)
    releve[chemin.rsplit("/", 1)[1]] = {"blend_mode": str(m.get_editor_property("blend_mode")),
                                        "utilise_par_le_maillage": any(
                                            e["materiau"] and e["materiau"].startswith(chemin) for e in releve["emplacements"])}
print(json.dumps(releve, ensure_ascii=False, indent=1))
