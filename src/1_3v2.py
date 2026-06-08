import numpy as np
from src.engine.scene.Scene import Scene
from src.engine.model.Cube import Cube
from src.engine.model.BrokenLine import BrokenLine
from src.math.Mat4x4 import Mat4x4

class TransformChain:
    def __init__(self, model):
        self.model = model
        self.chain = Mat4x4.identity()

    def add(self, matrix, label):
        self.chain = matrix * self.chain
        self.model.transformation = matrix
        print(f"\n--- Applying: {label} ---")
        print("Matrix:\n", matrix)
        self._report(label)
        self.model.apply_transformation_to_geometry()

    def _report(self, stage):
        p = Mat4x4.translation(self.model._pivot)
        trans = p * self.chain * p.inverse()
        pts = [trans * pt for pt in self.model._geometry]
        coords = [f"V{i}({pt.x:.2f}, {pt.y:.2f}, {pt.z:.2f})" for i, pt in enumerate(pts)]
        print(f"Nodes at {stage}:")
        for chunk in [coords[i:i+4] for i in range(0, len(coords), 4)]:
            print(" | ".join(chunk))

def task_1():
    cube = Cube()
    p = TransformChain(cube)
    p.add(Mat4x4.scale(2, 0.5, 1), "Scale X2, Y0.5")
    p.add(Mat4x4.rotation_euler(np.radians(30), np.radians(45), np.radians(60), "XYZ"), "Euler XYZ")
    p.add(Mat4x4.translation(-3, 2, 5), "Translate -3,2,5")

def task_2():
    cube = Cube()
    p = TransformChain(cube)
    R = Mat4x4.rotation_z(20, False) * Mat4x4.rotation_y(35, False) * Mat4x4.rotation_x(50, False)
    p.add(R, "Rotation ZYX")
    p.add(Mat4x4.translation(1, 3, -2), "Translation")

def task_3():
    print("\n=== TASK 3: XYZ vs ZYX ===")
    a, b, g = np.radians(45), np.radians(30), np.radians(60)
    mat_xyz = Mat4x4.rotation_x(a, True) * Mat4x4.rotation_y(b, True) * Mat4x4.rotation_z(g, True)
    mat_zyx = Mat4x4.rotation_z(g, True) * Mat4x4.rotation_y(b, True) * Mat4x4.rotation_x(a, True)
    print("Matrix XYZ:\n", mat_xyz)
    print("Matrix ZYX:\n", mat_zyx)

def task_4():
    print("\n=== TASK 4: Gimbal Lock Analysis ===")
    print("Formula: R = Rz(g) * Ry(90) * Rx(a)")
    print("Result: sin(90)=1, cos(90)=0. Matrix collapses into R(a+g) or R(a-g).")

def task_5():
    print("\n=== TASK 5: Gimbal Lock Experiment ===")
    def get_rot(a, b, g):
        return Mat4x4.rotation_x(a, True) * Mat4x4.rotation_y(b, True) * Mat4x4.rotation_z(g, True)
    R1 = get_rot(np.radians(30), np.radians(90), np.radians(45))
    R2 = get_rot(np.radians(40), np.radians(90), np.radians(35))
    print("R1 == R2 (Singularity proof):", np.allclose(R1.data, R2.data))

def task_6():
    print("\n=== TASK 6: Interpolation (Lerp) ===")
    for i in range(11):
        t = i / 10.0
        R = Mat4x4.rotation_euler(np.radians(t*90), np.radians(t*90), np.radians(t*90), "XYZ")
        v = R * np.array([0, 0, 1, 1])
        print(f"Step {i*10}%: Look vector {v[:3]}")

def task_7():
    print("\n=== TASK 7: Decomposition & Singularity ===")
    def extract(R):
        if abs(R[0, 2]) > 0.99:
            print("Gimbal Lock! Forcing alpha=0.")
            return 0, np.sign(R[0, 2])*np.pi/2, np.arctan2(R[1, 0], R[1, 1])
        return np.arctan2(R[1, 2], R[2, 2]), -np.arcsin(R[0, 2]), np.arctan2(R[0, 1], R[0, 0])
    R_sing = np.array([[0, 0, -1], [0, 1, 0], [1, 0, 0]])
    print("Extracted angles:", extract(R_sing))

if __name__ == "__main__":
    task_1()
    task_2()
    task_3()
    task_4()
    task_5()
    task_6()
    task_7()