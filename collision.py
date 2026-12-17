import pygame

def distance_point_to_segment(p, a, b):
    ab = b - a
    ap = p - a
    ab_len_sq = ab.length_squared()

    if ab_len_sq == 0:
        return p.distance_to(a)

    t = max(0.0, min(1.0, ap.dot(ab) / ab_len_sq))
    closest_point = a + ab * t
    return p.distance_to(closest_point)

def point_in_triangle(p, a, b, c):

    def sign(p1, p2, p3):
        return (p1.x - p3.x) * (p2.y - p3.y) - (p2.x - p3.x) * (p1.y - p3.y)

    d1 = sign(p, a, b)
    d2 = sign(p, b, c)
    d3 = sign(p, c, a)

    has_neg = (d1 < 0) or (d2 < 0) or (d3 < 0)
    has_pos = (d1 > 0) or (d2 > 0) or (d3 > 0)

    return not (has_neg and has_pos)

def triangle_collides_with_circle(triangle_points, circle_center, circle_radius):
    a, b, c = triangle_points
    p = circle_center
    r = circle_radius

    if point_in_triangle(p, a, b, c):
        return True

    edges = [(a, b), (b, c), (c, a)]
    for v1, v2 in edges:
        if distance_point_to_segment(p, v1, v2) <= r:
            return True

    return False
