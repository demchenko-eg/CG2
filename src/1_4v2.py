import numpy as np

def q_mult(q1, q2):
    return (q1[0]*q2[0] - q1[1]*q2[1] - q1[2]*q2[2] - q1[3]*q2[3],
            q1[0]*q2[1] + q1[1]*q2[0] + q1[2]*q2[3] - q1[3]*q2[2],
            q1[0]*q2[2] - q1[1]*q2[3] + q1[2]*q2[0] + q1[3]*q2[1],
            q1[0]*q2[3] + q1[1]*q2[2] - q1[2]*q2[1] + q1[3]*q2[0])

def q_to_mat(q):
    w, x, y, z = q
    return np.array([
        [1 - 2*y**2 - 2*z**2, 2*x*y - 2*z*w, 2*x*z + 2*y*w],
        [2*x*y + 2*z*w, 1 - 2*x**2 - 2*z**2, 2*y*z - 2*x*w],
        [2*x*z - 2*y*w, 2*y*z + 2*x*w, 1 - 2*x**2 - 2*y**2]
    ])

def mat_to_quat(R):
    tr = np.trace(R)
    if tr > 0:
        s = 0.5 / np.sqrt(tr + 1.0)
        return (0.25 / s, (R[2, 1] - R[1, 2]) * s, (R[0, 2] - R[2, 0]) * s, (R[1, 0] - R[0, 1]) * s)
    d = [R[0, 0], R[1, 1], R[2, 2]]
    i = np.argmax(d)
    if i == 0:
        s = 2.0 * np.sqrt(1.0 + R[0, 0] - R[1, 1] - R[2, 2])
        return ((R[2, 1] - R[1, 2]) / s, 0.25 * s, (R[0, 1] + R[1, 0]) / s, (R[0, 2] + R[2, 0]) / s)
    elif i == 1:
        s = 2.0 * np.sqrt(1.0 + R[1, 1] - R[0, 0] - R[2, 2])
        return ((R[0, 2] - R[2, 0]) / s, (R[0, 1] + R[1, 0]) / s, 0.25 * s, (R[1, 2] + R[2, 1]) / s)
    else:
        s = 2.0 * np.sqrt(1.0 + R[2, 2] - R[0, 0] - R[1, 1])
        return ((R[1, 0] - R[0, 1]) / s, (R[0, 2] + R[2, 0]) / s, (R[1, 2] + R[2, 1]) / s, 0.25 * s)

def task_0():
    u = np.array([1, 1, 1]) / np.sqrt(3)
    q = (np.cos(np.radians(30)), *(u * np.sin(np.radians(30))))
    print(f"T0: q={q}, |q|={np.linalg.norm(q):.2f}, Matrix:\n{q_to_mat(q)}")

def task_1():
    q = (np.cos(np.radians(45)), 0, 0, np.sin(np.radians(45)))
    v = (0, 1, 0, 0)
    inv = (q[0], -q[1], -q[2], -q[3])
    res = q_mult(q_mult(q, v), inv)
    print(f"T1: Rotated vector {res[1:]}")

def task_2():
    q1 = (np.cos(np.radians(22.5)), np.sin(np.radians(22.5)), 0, 0)
    q2 = (np.cos(np.radians(15)), 0, np.sin(np.radians(15)), 0)
    q_tot = q_mult(q2, q1)
    ang = 2 * np.arccos(q_tot[0])
    axis = np.array(q_tot[1:]) / np.sin(ang/2)
    print(f"T2: Total Q={q_tot}, Axis={axis}, Angle={np.degrees(ang):.1f}")

def task_3():
    print("T3: Quaternions avoid Gimbal Lock; orientation is unique.")

def task_4():
    R = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1]])
    print(f"T4: Quaternion from Matrix={mat_to_quat(R)}")

def task_5():
    M = np.array([[0, -2, 0, 10], [1, 0, 0, -5], [0, 0, 1.5, 3], [0, 0, 0, 1]])
    T = M[:3, 3]
    S = np.linalg.norm(M[:3, :3], axis=0)
    R = M[:3, :3] / S
    print(f"T5: T={T}, S={S}, Q={mat_to_quat(R)}")

if __name__ == "__main__":
    task_0(); task_1(); task_2(); task_3(); task_4(); task_5()