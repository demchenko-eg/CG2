import numpy as np

from src.engine.scene.Scene import Scene
from src.engine.model.Cube import Cube
from src.engine.model.SimplePolygon import SimplePolygon
from src.engine.model.BrokenLine import BrokenLine
from src.math.Mat4x4 import Mat4x4
from src.math.utils_matrix import decompose_affine, is_orthogonal


def display_nodes_snapshot(tag_name, element):
    if hasattr(element, 'polygons') and element.polygons:
        gathered_vertices = []
        registered_keys = set()
        anchor = Mat4x4.translation(element._pivot)
        anchor_inv = anchor.inverse()
        global_matrix = anchor * element.transformation * anchor_inv

        for face in element.polygons:
            face_anchor = Mat4x4.translation(face._pivot)
            face_anchor_inv = face_anchor.inverse()
            local_matrix = face_anchor * face.transformation * face_anchor_inv

            for vertex_node in face._geometry:
                calculated_vertex = global_matrix * local_matrix * vertex_node
                vertex_key = (round(calculated_vertex.x, 4), round(calculated_vertex.y, 4), round(calculated_vertex.z, 4))
                if vertex_key not in registered_keys:
                    registered_keys.add(vertex_key)
                    gathered_vertices.append(calculated_vertex)
        geometry_set = gathered_vertices
    else:
        anchor = Mat4x4.translation(element._pivot)
        anchor_inv = anchor.inverse()
        global_matrix = anchor * element.transformation * anchor_inv
        geometry_set = [global_matrix * vertex_node for vertex_node in element._geometry]

    formatted_coordinates = [f"V{idx}({node.x:.3f}, {node.y:.3f}, {node.z:.3f})" for idx, node in enumerate(geometry_set)]
    print(f"  [Geometry] {tag_name}:")
    for row_chunk in [formatted_coordinates[i:i + 4] for i in range(0, len(formatted_coordinates), 4)]:
        print("   " + " | ".join(row_chunk))


def build_viewport_settings(stage_idx, title_label):
    return {
        "coordinate_rect": (-6, -6, -6, 7, 7, 7),
        "title": f"Task {stage_idx}: {title_label}",
        "grid_show": True,
        "axis_show": True,
        "base_axis_show": False,
        "axis_color": ("red", "green", "blue"),
        "axis_line_style": "-."
    }


def task_1():
    print("\n" + "=" * 50 + "\nTASK 1\n" + "=" * 50)
    canvas = Scene(**build_viewport_settings("1", "Task 1"))
    box_model = Cube(alpha=0.15, color="cyan", edge_color="blue")
    canvas["origin_cube"] = box_model
    display_nodes_snapshot("Initial", box_model)

    matrix_rot = Mat4x4.rotation(45, axis=(1, 1, 0), is_radians=False)
    print("M1_Stage_1:\n", matrix_rot)
    box_model.transformation = matrix_rot
    display_nodes_snapshot("Stage 1", box_model)
    box_model.apply_transformation_to_geometry()

    matrix_trans = Mat4x4.translation(2, -1, 3)
    print("M1_Stage_2:\n", matrix_trans)
    box_model.transformation = matrix_trans
    display_nodes_snapshot("Stage 2", box_model)

    canvas["transformed_cube"] = box_model
    canvas.show()


def task_2():
    print("\n" + "=" * 50 + "\nTASK 2\n" + "=" * 50)
    canvas = Scene(**build_viewport_settings("2", "Task 2"))
    box_model = Cube(alpha=0.15, color="cyan", edge_color="blue")
    display_nodes_snapshot("Initial", box_model)

    matrix_scale = Mat4x4.scale(2, 0.5, 1.0)
    print("M2_Stage_1:\n", matrix_scale)
    box_model.transformation = matrix_scale
    display_nodes_snapshot("Stage 1", box_model)
    box_model.apply_transformation_to_geometry()

    matrix_euler = Mat4x4.rotation_euler(np.radians(30), np.radians(45), np.radians(60), configuration="XYZ")
    print("M2_Stage_2:\n", matrix_euler)
    box_model.transformation = matrix_euler
    display_nodes_snapshot("Stage 2", box_model)
    box_model.apply_transformation_to_geometry()

    matrix_trans = Mat4x4.translation(-3, 2, 5)
    print("M2_Stage_3:\n", matrix_trans)
    box_model.transformation = matrix_trans
    display_nodes_snapshot("Stage 3", box_model)

    canvas["transformed_cube"] = box_model
    canvas.show()


def task_3():
    print("\n" + "=" * 50 + "\nTASK 3\n" + "=" * 50)
    canvas = Scene(**build_viewport_settings("3", "Task 3"))
    box_model = Cube(alpha=0.15, color="cyan", edge_color="blue")
    display_nodes_snapshot("Initial", box_model)

    matrix_rz = Mat4x4.rotation_z(60, is_radians=False)
    print("M3_Stage_1:\n", matrix_rz)
    box_model.transformation = matrix_rz
    display_nodes_snapshot("Stage 1", box_model)
    box_model.apply_transformation_to_geometry()

    matrix_rdiag = Mat4x4.rotation(45, axis=(1, 1, 1), is_radians=False)
    print("M3_Stage_2:\n", matrix_rdiag)
    box_model.transformation = matrix_rdiag
    display_nodes_snapshot("Stage 2", box_model)
    box_model.apply_transformation_to_geometry()

    matrix_trans = Mat4x4.translation(4, -2, 1)
    print("M3_Stage_3:\n", matrix_trans)
    box_model.transformation = matrix_trans
    display_nodes_snapshot("Stage 3", box_model)

    canvas["transformed_cube"] = box_model
    canvas.show()


def task_4():
    print("\n" + "=" * 50 + "\nTASK 4\n" + "=" * 50)
    canvas = Scene(**build_viewport_settings("4", "Task 4"))
    box_model = Cube(alpha=0.15, color="cyan", edge_color="blue")
    display_nodes_snapshot("Initial", box_model)

    matrix_rz = Mat4x4.rotation_z(20, is_radians=False)
    matrix_ry = Mat4x4.rotation_y(35, is_radians=False)
    matrix_rx = Mat4x4.rotation_x(50, is_radians=False)
    matrix_zyx_comp = matrix_rx * matrix_ry * matrix_rz

    print("M4_Stage_1:\n", matrix_zyx_comp)
    box_model.transformation = matrix_zyx_comp
    display_nodes_snapshot("Stage 1", box_model)
    box_model.apply_transformation_to_geometry()

    matrix_trans = Mat4x4.translation(1, 3, -2)
    print("M4_Stage_2:\n", matrix_trans)
    box_model.transformation = matrix_trans
    display_nodes_snapshot("Stage 2", box_model)

    canvas["transformed_cube"] = box_model
    canvas.show()


def task_5():
    print("\n" + "=" * 50 + "\nTASK 5\n" + "=" * 50)
    canvas = Scene(**build_viewport_settings("5", "Task 5"))
    tetra_model = BrokenLine(
        0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0,
        0, 0, 1, 1, 0, 0,
        0, 0, 1, 0, 1, 0,
        color="crimson", linewidth=2.0
    )
    display_nodes_snapshot("Initial", tetra_model)

    np.random.seed(2026)
    generated_angle = np.random.uniform(10, 90)
    generated_axis = np.random.uniform(-1, 1, size=3)
    generated_shift = np.random.uniform(-5, 5, size=3)

    print(f"  [Random Angle]: {generated_angle:.2f}")
    print(f"  [Random Axis]: {generated_axis}")
    print(f"  [Random Shift]: {generated_shift}")

    matrix_random_rot = Mat4x4.rotation(generated_angle, axis=generated_axis, is_radians=False)
    matrix_random_trans = Mat4x4.translation(generated_shift)

    print("M5_Stage_1:\n", matrix_random_rot)
    tetra_model.transformation = matrix_random_rot
    display_nodes_snapshot("Stage 1", tetra_model)
    tetra_model.apply_transformation_to_geometry()

    print("M5_Stage_2:\n", matrix_random_trans)
    tetra_model.transformation = matrix_random_trans
    display_nodes_snapshot("Stage 2", tetra_model)

    canvas["tetrahedron"] = tetra_model
    canvas.show()


def task_6():
    print("\n" + "=" * 50 + "\nTASK 6\n" + "=" * 50)
    canvas = Scene(**build_viewport_settings("6", "Task 6"))
    box_model = Cube(alpha=0.15, color="cyan", edge_color="blue")
    display_nodes_snapshot("Initial", box_model)

    pivot_x, pivot_y, pivot_z = 2.0, 0.0, 3.0
    matrix_p = Mat4x4.translation(pivot_x, pivot_y, pivot_z)
    matrix_ry = Mat4x4.rotation_y(45, is_radians=False)
    matrix_pivot_comp = matrix_p * matrix_ry * matrix_p.inverse()

    print("M6_Stage_1:\n", matrix_pivot_comp)
    box_model.transformation = matrix_pivot_comp
    display_nodes_snapshot("Stage 1", box_model)
    box_model.apply_transformation_to_geometry()

    matrix_trans = Mat4x4.translation(-1, 2, 4)
    print("M6_Stage_2:\n", matrix_trans)
    box_model.transformation = matrix_trans
    display_nodes_snapshot("Stage 2", box_model)

    canvas["transformed_cube"] = box_model
    canvas.show()


def task_7():
    print("\n" + "=" * 50 + "\nTASK 7\n" + "=" * 50)
    canvas = Scene(**build_viewport_settings("7", "Task 7"))
    box_model = Cube(alpha=0.15, color="cyan", edge_color="blue")
    display_nodes_snapshot("Initial", box_model)

    pivot_x, pivot_y, pivot_z = 1.0, 2.0, 3.0
    matrix_p = Mat4x4.translation(pivot_x, pivot_y, pivot_z)
    matrix_p_inv = matrix_p.inverse()

    matrix_sz = Mat4x4.scale(1.0, 1.0, 3.0)
    matrix_pivot_scale = matrix_p * matrix_sz * matrix_p_inv

    print("M7_Stage_1:\n", matrix_pivot_scale)
    box_model.transformation = matrix_pivot_scale
    display_nodes_snapshot("Stage 1", box_model)
    box_model.apply_transformation_to_geometry()

    matrix_rz = Mat4x4.rotation_z(30, is_radians=False)
    matrix_pivot_rot = matrix_p * matrix_rz * matrix_p_inv

    print("M7_Stage_2:\n", matrix_pivot_rot)
    box_model.transformation = matrix_pivot_rot
    display_nodes_snapshot("Stage 2", box_model)

    canvas["transformed_cube"] = box_model
    canvas.show()


def task_8():
    print("\n" + "=" * 50 + "\nTASK 8\n" + "=" * 50)
    canvas = Scene(**build_viewport_settings("8", "Task 8"))
    polygon_tri = SimplePolygon(1, 2, 3, 4, 5, 6, 7, 8, 9, color="orange", edgecolor="darkorange")
    display_nodes_snapshot("Initial", polygon_tri)

    shift_x, shift_y, shift_z = 2.0, 3.0, 4.0
    matrix_space = Mat4x4.translation(shift_x, shift_y, shift_z)
    matrix_raxis = Mat4x4.rotation(90, axis=(1, 1, 1), is_radians=False)
    matrix_space_axis = matrix_space * matrix_raxis * matrix_space.inverse()

    print("M8_Stage_1:\n", matrix_space_axis)
    polygon_tri.transformation = matrix_space_axis
    display_nodes_snapshot("Stage 1", polygon_tri)
    polygon_tri.apply_transformation_to_geometry()

    matrix_trans = Mat4x4.translation(0, -3, 2)
    print("M8_Stage_2:\n", matrix_trans)
    polygon_tri.transformation = matrix_trans
    display_nodes_snapshot("Stage 2", polygon_tri)

    canvas["triangle"] = polygon_tri
    canvas.show()


def task_9():
    print("\n" + "=" * 50 + "\nTASK 9\n" + "=" * 50)
    canvas = Scene(**build_viewport_settings("9", "Task 9"))
    polygon_rect = SimplePolygon(1, 2, 0, 4, 2, 0, 4, 5, 0, 1, 5, 0, color="lightgreen", edgecolor="green")
    display_nodes_snapshot("Initial", polygon_rect)

    pivot_x, pivot_y, pivot_z = 3.0, 3.0, 0.0
    matrix_p = Mat4x4.translation(pivot_x, pivot_y, pivot_z)
    matrix_p_inv = matrix_p.inverse()

    matrix_ry = Mat4x4.rotation_y(60, is_radians=False)
    matrix_pivot_y = matrix_p * matrix_ry * matrix_p_inv

    print("M9_Stage_1:\n", matrix_pivot_y)
    polygon_rect.transformation = matrix_pivot_y
    display_nodes_snapshot("Stage 1", polygon_rect)
    polygon_rect.apply_transformation_to_geometry()

    matrix_rx = Mat4x4.rotation_x(30, is_radians=False)
    matrix_pivot_x = matrix_p * matrix_rx * matrix_p_inv

    print("M9_Stage_2:\n", matrix_pivot_x)
    polygon_rect.transformation = matrix_pivot_x
    display_nodes_snapshot("Stage 2", polygon_rect)

    canvas["rect"] = polygon_rect
    canvas.show()


def task_10():
    print("\n" + "=" * 50 + "\nTASK 10\n" + "=" * 50)
    canvas = Scene(**build_viewport_settings("10", "Task 10"))
    box_model = Cube(alpha=0.15, color="cyan", edge_color="blue")
    display_nodes_snapshot("Initial", box_model)

    pivot_x, pivot_y, pivot_z = 1.0, 1.0, 1.0
    matrix_p = Mat4x4.translation(pivot_x, pivot_y, pivot_z)
    matrix_p_inv = matrix_p.inverse()

    matrix_sx = Mat4x4.scale(2.0, 1.0, 1.0)
    matrix_pivot_scale = matrix_p * matrix_sx * matrix_p_inv

    print("M10_Stage_1:\n", matrix_pivot_scale)
    box_model.transformation = matrix_pivot_scale
    display_nodes_snapshot("Stage 1", box_model)
    box_model.apply_transformation_to_geometry()

    matrix_ry = Mat4x4.rotation_y(45, is_radians=False)
    matrix_pivot_rot = matrix_p * matrix_ry * matrix_p_inv

    print("M10_Stage_2:\n", matrix_pivot_rot)
    box_model.transformation = matrix_pivot_rot
    display_nodes_snapshot("Stage 2", box_model)
    box_model.apply_transformation_to_geometry()

    matrix_trans = Mat4x4.translation(-3, 4, 2)
    print("M10_Stage_3:\n", matrix_trans)
    box_model.transformation = matrix_trans
    display_nodes_snapshot("Stage 3", box_model)

    canvas["transformed_cube"] = box_model
    canvas.show()


def task_11():
    print("\n" + "=" * 50 + "\nTASK 11\n" + "=" * 50)
    rotation_world_x = Mat4x4.rotation_x(30, is_radians=False)
    rotation_world_y = Mat4x4.rotation_y(45, is_radians=False)
    rotation_world_z = Mat4x4.rotation_z(60, is_radians=False)
    matrix_world_chain = rotation_world_z * rotation_world_y * rotation_world_x

    rotation_local_z = Mat4x4.rotation_z(60, is_radians=False)
    rotation_local_y = Mat4x4.rotation_y(45, is_radians=False)
    rotation_local_x = Mat4x4.rotation_x(30, is_radians=False)
    matrix_local_chain = rotation_local_z * rotation_local_y * rotation_local_x

    print("M11_Matrix_A:\n", matrix_world_chain)
    print("M11_Matrix_B:\n", matrix_local_chain)
    print("  [Verification] Identical: ", np.allclose(matrix_world_chain.data, matrix_local_chain.data, atol=1e-5))

    reference_cube = Cube()
    reference_cube.transformation = matrix_world_chain
    display_nodes_snapshot("Final Coordinates", reference_cube)


def task_12():
    print("\n" + "=" * 50 + "\nTASK 12\n" + "=" * 50)
    source_t = Mat4x4.translation(2.5, -1.8, 4.2)
    source_r = Mat4x4.rotation(45, axis=(0, 1, 1), is_radians=False)
    source_s = Mat4x4.scale(1.5, 2.0, 0.8)
    opaque_matrix = source_t * source_r * source_s

    print("M12_Input:\n", opaque_matrix)
    extracted_t, extracted_r, extracted_s, extracted_ax, extracted_ang = decompose_affine(opaque_matrix)

    print(f"  [T]: dx = {extracted_t[0]:.3f}, dy = {extracted_t[1]:.3f}, dz = {extracted_t[2]:.3f}")
    print(f"  [S]: sx = {extracted_s[0]:.3f}, sy = {extracted_s[1]:.3f}, sz = {extracted_s[2]:.3f}")
    print(f"  [R] Orthogonal: {is_orthogonal(extracted_r)}")

    matrix_trace = extracted_r[0, 0] + extracted_r[1, 1] + extracted_r[2, 2]
    computed_angle = np.arccos(np.clip((matrix_trace - 1.0) / 2.0, -1.0, 1.0))
    normalized_axis = extracted_ax / np.linalg.norm(extracted_ax) if np.linalg.norm(extracted_ax) != 0 else extracted_ax

    print(f"  [Angle θ]: {np.degrees(computed_angle):.1f}")
    print(f"  [Axis Vector L]: ({normalized_axis[0]:.3f}, {normalized_axis[1]:.3f}, {normalized_axis[2]:.3f})")


def task_13():
    print("\n" + "=" * 50 + "\nTASK 13\n" + "=" * 50)
    wire_tetra = BrokenLine(0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 1, 0, color="red")
    display_nodes_snapshot("Initial", wire_tetra)

    step_m1 = Mat4x4.rotation_x(45, is_radians=False)
    wire_tetra.transformation = step_m1
    display_nodes_snapshot("Stage 1", wire_tetra)
    wire_tetra.apply_transformation_to_geometry()

    step_m2 = Mat4x4.translation(0, 2, 0)
    wire_tetra.transformation = step_m2
    display_nodes_snapshot("Stage 2", wire_tetra)
    wire_tetra.apply_transformation_to_geometry()

    step_m3 = Mat4x4.rotation_z(30, is_radians=False)
    wire_tetra.transformation = step_m3
    display_nodes_snapshot("Stage 3", wire_tetra)


def task_15():
    print("\n" + "=" * 50 + "\nTASK 15\n" + "=" * 50)
    pivot_x, pivot_y, pivot_z = 1.0, 1.0, 1.0
    matrix_p = Mat4x4.translation(pivot_x, pivot_y, pivot_z)
    matrix_pivot_scale = matrix_p * Mat4x4.scale(2.0, 2.0, 2.0) * matrix_p.inverse()
    matrix_local_rot = Mat4x4.rotation_y(90, is_radians=False)
    matrix_global_trans = Mat4x4.translation(-3, 4, 2)
    composite_chain = matrix_global_trans * (matrix_pivot_scale * matrix_local_rot)

    print("M15_Total_Chain:\n", composite_chain)
    final_cube = Cube()
    final_cube.transformation = composite_chain
    display_nodes_snapshot("Final Coordinates", final_cube)

    t_vec, r_mat, s_vec, axis_line, angle_val = decompose_affine(composite_chain)
    if np.linalg.norm(axis_line) > 1e-6:
        axis_line = axis_line / np.linalg.norm(axis_line)

    print(f"  [Recovery S]: ({s_vec[0]:.1f}, {s_vec[1]:.1f}, {s_vec[2]:.1f})")
    print(f"  [Recovery Angle]: {np.degrees(angle_val):.1f}")
    print(f"  [Recovery Axis]: ({axis_line[0]:.3f}, {axis_line[1]:.3f}, {axis_line[2]:.3f})")


if __name__ == "__main__":
    task_1()
    task_2()
    task_3()
    task_4()
    task_5()
    task_6()
    task_7()
    task_8()
    task_9()
    task_10()
    task_11()
    task_12()
    task_13()
    task_15()