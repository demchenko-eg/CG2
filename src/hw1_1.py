import numpy as np

from engine.scene.Scene import Scene
from engine.model.Polygon import Polygon
from math.Mat3x3 import Mat3x3
from math.utils_matrix import decompose_affine3


def print_vertices(title, geometry):
    coords = [f"{chr(65 + i)}': ({pt.x:.3f}, {pt.y:.3f})" for i, pt in enumerate(geometry)]
    print(f"  {title}: " + " | ".join(coords))


def get_base_scene_params(title):
    return {
        "coordinate_rect": (-3, -3, 6, 6),
        "title": title,
        "grid_show": True,
        "axis_show": True,
        "base_axis_show": False,
        "axis_color": ("red", "green"),
        "axis_line_style": "-."
    }


def task_1():
    print("\n" + "=" * 50 + "\nЗАВДАННЯ 1\n" + "=" * 50)
    scene = Scene(**get_base_scene_params("Task 1"))
    poly = Polygon(0, 0, 1, 0, 1, 1, 0, 1, color="blue", vertices_show=True)
    scene["origin"] = poly
    print_vertices("Початкові координати", poly.transformed_geometry)

    R = Mat3x3.rotation(30, is_radians=False)
    print("Матриця Етапу 1 (Поворот 30°):\n", R)
    poly.transformation = R
    print_vertices("Координати після Етапу 1", poly.transformed_geometry)
    poly.apply_transformation_to_geometry()

    T = Mat3x3.translation(2, 3)
    print("Матриця Етапу 2 (Переміщення 2,3):\n", T)
    poly.transformation = T
    print_vertices("Фінальні координати (Етап 2)", poly.transformed_geometry)

    scene["transformed"] = poly
    scene.show()


def task_2():
    print("\n" + "=" * 50 + "\nЗАВДАННЯ 2\n" + "=" * 50)
    scene = Scene(**get_base_scene_params("Task 2"))
    poly = Polygon(0, 0, 1, 0, 1, 1, 0, 1, color="blue", vertices_show=True)
    scene["origin"] = poly
    print_vertices("Початкові координати", poly.transformed_geometry)

    S = Mat3x3.scale(2, 1)
    print("Матриця Етапу 1 (Розтяг X у 2 рази):\n", S)
    poly.transformation = S
    print_vertices("Координати після Етапу 1", poly.transformed_geometry)
    poly.apply_transformation_to_geometry()

    R = Mat3x3.rotation(45, is_radians=False)
    print("Матриця Етапу 2 (Поворот 45°):\n", R)
    poly.transformation = R
    print_vertices("Фінальні координати (Етап 2)", poly.transformed_geometry)

    scene["transformed"] = poly
    scene.show()


def task_3():
    print("\n" + "=" * 50 + "\nЗАВДАННЯ 3\n" + "=" * 50)
    scene = Scene(**get_base_scene_params("Task 3"))
    poly = Polygon(0, 0, 1, 0, 1, 1, 0, 1, color="blue", vertices_show=True)
    scene["origin"] = poly
    print_vertices("Початкові координати", poly.transformed_geometry)

    R = Mat3x3.rotation(90, is_radians=False)
    print("Матриця Етапу 1 (Поворот 90°):\n", R)
    poly.transformation = R
    print_vertices("Координати після Етапу 1", poly.transformed_geometry)
    poly.apply_transformation_to_geometry()

    T = Mat3x3.translation(2, 3)
    print("Матриця Етапу 2 (Переміщення 2,3):\n", T)
    poly.transformation = T
    print_vertices("Фінальні координати (Етап 2)", poly.transformed_geometry)

    scene["transformed"] = poly
    scene.show()


def task_4():
    print("\n" + "=" * 50 + "\nЗАВДАННЯ 4\n" + "=" * 50)
    scene = Scene(**get_base_scene_params("Task 4"))
    poly = Polygon(0, 0, 1, 0, 1, 1, 0, 1, color="blue", vertices_show=True)
    scene["origin"] = poly
    print_vertices("Початкові координати", poly.transformed_geometry)

    S = Mat3x3.scale(1, 3)
    print("Матриця Етапу 1 (Розтяг Y у 3 рази):\n", S)
    poly.transformation = S
    print_vertices("Координати після Етапу 1", poly.transformed_geometry)
    poly.apply_transformation_to_geometry()

    R = Mat3x3.rotation(60, is_radians=False)
    print("Матриця Етапу 2 (Поворот 60°):\n", R)
    poly.transformation = R
    print_vertices("Фінальні координати (Етап 2)", poly.transformed_geometry)

    scene["transformed"] = poly
    scene.show()


def task_5():
    print("\n" + "=" * 50 + "\nЗАВДАННЯ 5\n" + "=" * 50)
    scene = Scene(**get_base_scene_params("Task 5"))
    poly = Polygon(0, 0, 1, 0, 1, 1, 0, 1, color="blue", vertices_show=True)
    scene["origin"] = poly
    print_vertices("Початкові координати", poly.transformed_geometry)

    T = Mat3x3.translation(1, -1)
    print("Матриця Етапу 1 (Переміщення 1,-1):\n", T)
    poly.transformation = T
    print_vertices("Координати після Етапу 1", poly.transformed_geometry)
    poly.apply_transformation_to_geometry()

    S = Mat3x3.scale(2, 2)
    print("Матриця Етапу 2 (Масштабування у 2 рази):\n", S)
    poly.transformation = S
    print_vertices("Фінальні координати (Етап 2)", poly.transformed_geometry)

    scene["transformed"] = poly
    scene.show()


def task_6():
    print("\n" + "=" * 50 + "\nЗАВДАННЯ 6\n" + "=" * 50)
    S = Mat3x3.scale(1, 3)
    R = Mat3x3.rotation(60, False)
    T = Mat3x3.translation(2, 3)

    M_A = T * R * S
    M_B = R * S * T
    print("Повна матриця порядку А (S -> R -> T):\n", M_A)
    print("Повна матриця порядку Б (T -> S -> R):\n", M_B)

    poly_A = Polygon(0, 0, 1, 0, 1, 1, 0, 1, color="red")
    poly_A.transformation = M_A
    print_vertices("Координати для порядку А", poly_A.transformed_geometry)

    poly_B = Polygon(0, 0, 1, 0, 1, 1, 0, 1, color="purple")
    poly_B.transformation = M_B
    print_vertices("Координати для порядку Б", poly_B.transformed_geometry)

    scene = Scene(**get_base_scene_params("Task 6"))
    scene["origin"] = Polygon(0, 0, 1, 0, 1, 1, 0, 1, color="blue", line_style="--")
    scene["Order_A"] = poly_A
    scene["Order_B"] = poly_B
    scene.show()


def task_7():
    print("\n" + "=" * 50 + "\nЗАВДАННЯ 7\n" + "=" * 50)
    pivots = [(0.5, 0.5), (0.0, 1.0), (1.0, 1.0), (2.0, 2.0)]
    scene = Scene(**get_base_scene_params("Task 7"))
    scene["origin"] = Polygon(0, 0, 1, 0, 1, 1, 0, 1, color="blue", line_style=":")
    colors = ["red", "green", "orange", "purple"]

    for idx, (px, py) in enumerate(pivots):
        poly = Polygon(0, 0, 1, 0, 1, 1, 0, 1, color=colors[idx])
        poly.pivot(px, py)
        poly.rotation = np.radians(60)

        T_p = Mat3x3.translation(px, py)
        R = Mat3x3.rotation(60, is_radians=False)
        M_global = T_p * R * T_p.inverse()

        print(f"Загальна матриця трансформації для Pivot ({px}, {py}):\n", M_global)
        print_vertices(f"Координати після повороту навколо Pivot ({px}, {py})", poly.transformed_geometry)
        scene[f"pivot_poly_{idx}"] = poly

    scene.show()


def task_8():
    print("\n" + "=" * 50 + "\nЗАВДАННЯ 8\n" + "=" * 50)
    pivots = [(0.5, 0.5), (0.0, 1.0), (1.0, 1.0), (2.0, 2.0)]
    scene = Scene(**get_base_scene_params("Task 8"))
    scene["origin"] = Polygon(0, 0, 1, 0, 1, 1, 0, 1, color="blue", line_style=":")
    colors = ["red", "green", "orange", "purple"]

    for idx, (px, py) in enumerate(pivots):
        poly = Polygon(0, 0, 1, 0, 1, 1, 0, 1, color=colors[idx])
        poly.pivot(px, py)
        poly.scale = (2, 3)

        T_p = Mat3x3.translation(px, py)
        S = Mat3x3.scale(2, 3)
        M_global = T_p * S * T_p.inverse()

        print(f"Загальна матриця розтягу для Pivot ({px}, {py}):\n", M_global)
        print_vertices(f"Координати після розтягу відносно Pivot ({px}, {py})", poly.transformed_geometry)
        scene[f"scale_poly_{idx}"] = poly

    scene.show()


def task_9():
    print("\n" + "=" * 50 + "\nЗАВДАННЯ 9\n" + "=" * 50)
    p1 = Polygon(0, 0, 1, 0, 1, 1, 0, 1, color="red")
    p1.pivot(1.0, 1.0)
    p1.scale = (2, 1)
    p1.apply_transformation_to_geometry()
    p1.translation = (3, -2)
    print_vertices("Координати Порядку 1 (S_pivot -> Translation)", p1.transformed_geometry)

    p2 = Polygon(0, 0, 1, 0, 1, 1, 0, 1, color="green")
    p2.translation = (3, -2)
    p2.apply_transformation_to_geometry()
    p2.pivot(1.0, 1.0)
    p2.scale = (2, 1)
    print_vertices("Координати Порядку 2 (Translation -> S_pivot)", p2.transformed_geometry)

    scene = Scene(**get_base_scene_params("Task 9"))
    scene["origin"] = Polygon(0, 0, 1, 0, 1, 1, 0, 1, color="blue", line_style="--")
    scene["case1"] = p1
    scene["case2"] = p2
    scene.show()


def task_10():
    print("\n" + "=" * 50 + "\nЗАВДАННЯ 10\n" + "=" * 50)
    px, py = 0.5, 0.5
    P = Mat3x3.translation(px, py)
    P_inv = P.inverse()
    S_p = P * Mat3x3.scale(2, 2) * P_inv
    R_p = P * Mat3x3.rotation(30, False) * P_inv
    T_v = Mat3x3.translation(1, -1)

    M1 = T_v * R_p * S_p
    M2 = R_p * S_p * T_v
    M3 = R_p * T_v * S_p

    print("Матриця Порядку 1 (S -> R -> T):\n", M1)
    print("Матриця Порядку 2 (T -> S -> R):\n", M2)
    print("Матриця Порядку 3 (S -> T -> R):\n", M3)

    p1 = Polygon(0, 0, 1, 0, 1, 1, 0, 1, color="red")
    p1.transformation = M1
    print_vertices("Координати Порядку 1", p1.transformed_geometry)

    p2 = Polygon(0, 0, 1, 0, 1, 1, 0, 1, color="green")
    p2.transformation = M2
    print_vertices("Координати Порядку 2", p2.transformed_geometry)

    p3 = Polygon(0, 0, 1, 0, 1, 1, 0, 1, color="purple")
    p3.transformation = M3
    print_vertices("Координати Порядку 3", p3.transformed_geometry)

    scene = Scene(**get_base_scene_params("Task 10"))
    scene["origin"] = Polygon(0, 0, 1, 0, 1, 1, 0, 1, color="blue", line_style="--")
    scene["m1"] = p1
    scene["m2"] = p2
    scene["m3"] = p3
    scene.show()


def task_11():
    print("\n" + "=" * 50 + "\nЗАВДАННЯ 11\n" + "=" * 50)
    T = Mat3x3([
        [2.934, -0.416, 2.000],
        [0.624, 1.956, 3.400],
        [0.000, 0.000, 1.000]
    ])
    T_inv = T.inverse()
    print("Матриця зворотної трансформації T^(-1):\n", T_inv)

    v_global = [np.array([2.0, 3.4]), np.array([4.9, 4.0]), np.array([4.5, 6.0]), np.array([1.6, 5.4])]
    v_local_pts = []
    print("Відновлені координати в локальній СК:")
    for i, pt in enumerate(v_global):
        v_hom = np.array([pt[0], pt[1], 1.0])
        v_loc = T_inv.data @ v_hom
        print(f"  {chr(65 + i)}: ({round(v_loc[0]):.1f}, {round(v_loc[1]):.1f})")
        v_local_pts.append(v_loc[:2])

    scene = Scene(**get_base_scene_params("Task 11"))
    scene["global_poly"] = Polygon(*[c for pt in v_global for c in pt], color="red", vertices_show=True)
    scene["local_poly"] = Polygon(*[c for pt in v_local_pts for c in pt], color="blue", vertices_show=True)
    scene.show()


def task_12():
    print("\n" + "=" * 50 + "\nЗАВДАННЯ 12\n" + "=" * 50)
    T = Mat3x3([
        [0.866, 0.5, 4.0],
        [0.5, 0.866, 3.0],
        [0.0, 0.0, 1.0]
    ])
    print("Вхідна матриця T:\n", T)
    try:
        translation, angle, scales = decompose_affine3(T)
        print(f"Успішний розклад: T={translation}, R={np.degrees(angle):.1f}°, S={scales}")
    except ValueError:
        print("АНАЛІТИЧНИЙ ВИСНОВОК: Матриця містить неортогональний зсув (Shear). Чистий TRS розклад неможливий.")

    scene = Scene(**get_base_scene_params("Task 12"))
    scene["origin"] = Polygon(0, 0, 1, 0, 1, 1, 0, 1, color="blue", line_style=":")
    poly = Polygon(0, 0, 1, 0, 1, 1, 0, 1, color="red")
    poly.transformation = T
    scene["sheared"] = poly
    scene.show()


def task_13():
    print("\n" + "=" * 50 + "\nЗАВДАННЯ 13\n" + "=" * 50)
    T = Mat3x3([
        [1.414, -2.121, 1.0],
        [1.414, 2.121, 1.0],
        [0.0, 0.0, 1.0]
    ])
    translation, angle, scales = decompose_affine3(T)
    print("КОМПОНЕНТИ ДЕКОМПОЗИЦІЇ:")
    print(f"  Переміщення (Translation): dx = {round(translation[0]):.1f}, dy = {round(translation[1]):.1f}")
    print(f"  Масштабування (Scale):      sx = {round(scales[0]):.1f}, sy = {round(scales[1]):.1f}")
    print(f"  Поворот (Rotation):         кут = {round(np.degrees(angle)):.1f}°")

    scene = Scene(**get_base_scene_params("Task 13"))
    scene["origin"] = Polygon(0, 0, 1, 0, 1, 1, 0, 1, color="blue", line_style=":")
    poly = Polygon(0, 0, 1, 0, 1, 1, 0, 1, color="red")
    poly.transformation = T
    scene["transformed"] = poly
    scene.show()


def task_14():
    print("\n" + "=" * 50 + "\nЗАВДАННЯ 14\n" + "=" * 50)
    T_given = Mat3x3([
        [1.732, -1.0, 5.0],
        [1.0, 1.732, -3.0],
        [0.0, 0.0, 1.0]
    ])
    px, py = 1.0, 1.0
    translation, angle, scales = decompose_affine3(T_given)

    P = Mat3x3.translation(px, py)
    S_rec = Mat3x3.scale(scales[0], scales[1])
    R_rec = Mat3x3.rotation(angle, is_radians=True)
    M_pivot_recovered = P * R_rec * S_rec * P.inverse()
    T_pure_mat = T_given * M_pivot_recovered.inverse()

    print("КОМПОНЕНТИ РОЗКЛАДУ НАВКОЛО PIVOT (1,1):")
    print(f"  Масштабування (Scale): sx = {round(scales[0]):.1f}, sy = {round(scales[1]):.1f}")
    print(f"  Поворот (Rotation):    кут = {round(np.degrees(angle)):.1f}°")
    print(f"  Чисте переміщення:     dx = {round(T_pure_mat[0, 2]):.1f}, dy = {round(T_pure_mat[1, 2]):.1f}")

    scene = Scene(**get_base_scene_params("Task 14"))
    scene["origin"] = Polygon(0, 0, 1, 0, 1, 1, 0, 1, color="blue", line_style=":")
    poly = Polygon(0, 0, 1, 0, 1, 1, 0, 1, color="red")
    poly.transformation = T_given
    scene["final_shape"] = poly
    scene.show()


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
    task_14()