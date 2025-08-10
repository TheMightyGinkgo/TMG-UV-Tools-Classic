
bl_info = {
    "name": "UV Tools Panel (Classic Style)",
    "blender": (3, 0, 0),
    "category": "UV",
    "author": "The Mighty Ginkgo",
    "version": (1, 1),
    "description": "Classic UV unwrap buttons including Project from View, for Blender 3.0",
}

import bpy

class UV_PT_ToolsPanel(bpy.types.Panel):
    bl_label = "UV Tools (Classic)"
    bl_idname = "VIEW3D_PT_uv_tools_classic"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "UV Tools"

    def draw(self, context):
        layout = self.layout
        obj = context.active_object

        if obj and obj.mode == 'EDIT':
            layout.label(text="Seam Tools:")
            row = layout.row(align=True)
            row.operator("mesh.mark_seam", text="Mark Seam").clear = False
            row.operator("mesh.mark_seam", text="Clear Seam").clear = True

            layout.separator()
            layout.label(text="Unwrap Methods:")
            layout.operator("uv.unwrap", text="Unwrap")
            layout.operator("uv.smart_project", text="Smart UV Project")
            layout.operator("uv.follow_active_quads", text="Follow Active Quads")
            layout.operator("uv.lightmap_pack", text="Lightmap Pack")

            layout.separator()
            layout.label(text="Project From View:")
            layout.operator("uv.project_from_view", text="Perspective").orthographic = False
            layout.operator("uv.project_from_view", text="Bounds (2D)").orthographic = True
        else:
            layout.label(text="Switch to Edit Mode")

def register():
    bpy.utils.register_class(UV_PT_ToolsPanel)

def unregister():
    bpy.utils.unregister_class(UV_PT_ToolsPanel)

if __name__ == "__main__":
    register()
