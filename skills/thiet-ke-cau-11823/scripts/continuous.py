"""HL-93 trên dầm liên tục nhiều nhịp — đường ảnh hưởng, đường bao M, phản lực, lực cắt gối.

Quy tắc xếp tải: Điều 6.1.3.1 TCVN 11823-3:2017 (tr.24–25), đã khóa trong
references/phan-2-3-tai-trong.md mục C:
  - max(xe hai trục + làn, xe tải có trục sau 4,3–9,0 m + làn);
  - mô men âm giữa các điểm uốn ngược chiều (tải rải đều mọi nhịp) và phản lực gối giữa:
    thêm trường hợp 90%·(2 xe tải, trục trước xe này cách trục sau xe kia 15 000 mm,
    trục 145 kN cách 4 300 mm) + 90%·làn;
  - trục không gây ứng lực lớn nhất bỏ qua; tải làn đặt trên đoạn đường ảnh hưởng cùng dấu.

Giả thiết mô hình (ngoài chuẩn, phải ghi trong thuyết minh): EI không đổi trên toàn dầm,
gối cứng không lún. Kết quả cho MỘT làn, chưa nhân IM, m và hệ số phân bố g.
"""
from bridge_calc import (IM, LANE_LOAD, TANDEM_AXLES, TANDEM_SPACING, TRUCK_AXLES,
                         TRUCK_FRONT_SPACING, TRUCK_REAR_SPACING, TRUCK_REAR_SPACING_FATIGUE)

DX = 0.1                 # m, bước lưới đặt tải; mọi khoảng cách trục là bội của DX
TWO_TRUCK_GAP = 15.0     # m, trục trước xe sau -> trục sau xe trước (6.1.3.1, tr.24)
TWO_TRUCK_REAR = 4.3     # m, khoảng trục 145 kN khi xét 2 xe
FACTOR_TWO_TRUCKS = 0.9  # 90% (6.1.3.1)
_EPS = 1e-7


def _idx(length):
    k = round(length / DX)
    if abs(k * DX - length) > 1e-6:
        raise ValueError(f"{length} m không phải bội của {DX} m")
    return k


def _supports(spans):
    if not spans or any(s <= 0 for s in spans):
        raise ValueError("nhịp phải dương")
    for s in spans:
        _idx(s)
    xs = [0.0]
    for s in spans:
        xs.append(xs[-1] + s)
    return xs


def _solve(a, b):
    """Khử Gauss có chọn trụ, hệ nhỏ (số gối giữa)."""
    n = len(b)
    m = [row[:] + [b[i]] for i, row in enumerate(a)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(m[r][c]))
        m[c], m[p] = m[p], m[c]
        for r in range(c + 1, n):
            f = m[r][c] / m[c][c]
            for k in range(c, n + 1):
                m[r][k] -= f * m[c][k]
    x = [0.0] * n
    for r in range(n - 1, -1, -1):
        x[r] = (m[r][n] - sum(m[r][k] * x[k] for k in range(r + 1, n))) / m[r][r]
    return x


def _simple_defl(L, a, x):
    """Độ võng (EI = 1, chiều xuống dương) tại x của dầm giản đơn L do tải đơn vị tại a."""
    if x > a:
        a, x = L - a, L - x
    b = L - a
    return b * x * (L * L - b * b - x * x) / (6 * L)


class _Beam:
    """Dầm liên tục EI không đổi: phương pháp lực, ẩn là phản lực các gối giữa."""

    def __init__(self, spans):
        self.sup = _supports(spans)
        self.L = self.sup[-1]
        self.inner = self.sup[1:-1]
        self.flex = [[_simple_defl(self.L, sk, si) for sk in self.inner] for si in self.inner]

    def reactions(self, a):
        """Phản lực mọi gối (hướng lên dương) do tải đơn vị hướng xuống tại a."""
        L = self.L
        r_in = _solve(self.flex, [_simple_defl(L, a, si) for si in self.inner]) if self.inner else []
        # cân bằng: tổng = 1, mô men quanh gối trái
        mom = a - sum(r * s for r, s in zip(r_in, self.inner))
        r_right = mom / L
        r_left = 1 - r_right - sum(r_in)
        return [r_left] + r_in + [r_right]

    def moment(self, a, x):
        r = self.reactions(a)
        m = sum(rj * (x - sj) for rj, sj in zip(r, self.sup) if sj <= x)
        return m - (x - a if a < x else 0.0)

    def shear(self, a, x):
        """Lực cắt V(x) = tổng lực bên trái mặt cắt (hướng lên dương)."""
        r = self.reactions(a)
        v = sum(rj for rj, sj in zip(r, self.sup) if sj <= x)
        return v - (1.0 if a <= x else 0.0)


def influence_line(spans, kind, where):
    """Đường ảnh hưởng trên lưới DX. kind: 'M' (where = x, m), 'V' (where = x, m;
    dùng x ± ε để chọn mép gối), 'R' (where = chỉ số gối 0..n). Trả về (xs, ys)."""
    beam = _Beam(spans)
    n = _idx(beam.L)
    xs = [k * DX for k in range(n + 1)]
    if kind == "R":
        ys = [beam.reactions(a)[where] for a in xs]
    elif kind == "M":
        ys = [beam.moment(a, where) for a in xs]
    elif kind == "V":
        ys = [beam.shear(a, where) for a in xs]
    else:
        raise ValueError(kind)
    return xs, ys


# ---------------------------------------------------------------------------
# Xếp tải trên đường ảnh hưởng
# ---------------------------------------------------------------------------
def vehicle_extreme(il, axles, sign):
    """Cực trị Σ P·η khi đoàn trục chạy qua cầu; axles = [(offset theo ô lưới, P)].

    Trục có η ngược dấu với ứng lực đang xét bị bỏ qua (Điều 6.1.3.1, tr.25).
    sign = +1 lấy max dương, -1 lấy min âm. Trả về 0 nếu không có đoạn cùng dấu.
    """
    span = max(o for o, _ in axles)
    pad = [0.0] * span
    part = [max(v, 0.0) if sign > 0 else min(v, 0.0) for v in il]
    ext = pad + part + pad
    n = len(il) + span
    best = 0.0
    for start in range(n):
        v = sum(p * ext[start + o] for o, p in axles)
        if (sign > 0 and v > best) or (sign < 0 and v < best):
            best = v
    return best


def _to_grid(axles):
    return [(round(x / DX), p) for x, p in axles]


def _mirror(axles):
    length = max(x for x, _ in axles)
    return sorted((length - x, p) for x, p in axles)


def _truck_trains(axle_factor, spacing=None):
    lo, hi = TRUCK_REAR_SPACING if spacing is None else (spacing, spacing)
    out = []
    for k in range(round(lo / DX), round(hi / DX) + 1):
        s = k * DX
        axles = [(0.0, TRUCK_AXLES[0] * axle_factor), (TRUCK_FRONT_SPACING, TRUCK_AXLES[1] * axle_factor),
                 (TRUCK_FRONT_SPACING + s, TRUCK_AXLES[2] * axle_factor)]
        out += [_to_grid(axles), _to_grid(_mirror(axles))]
    return out


def _tandem_trains(axle_factor):
    return [_to_grid([(0.0, TANDEM_AXLES[0] * axle_factor), (TANDEM_SPACING, TANDEM_AXLES[1] * axle_factor)])]


def _two_truck_trains(axle_factor):
    front, r1, r2 = (p * axle_factor for p in TRUCK_AXLES)
    one = [(0.0, front), (TRUCK_FRONT_SPACING, r1), (TRUCK_FRONT_SPACING + TWO_TRUCK_REAR, r2)]
    length = TRUCK_FRONT_SPACING + TWO_TRUCK_REAR
    # xe đi theo chiều -x (trục trước ở bên trái); trục trước xe sau cách trục sau xe trước 15 m
    train = one + [(x + length + TWO_TRUCK_GAP, p) for x, p in one]
    return [_to_grid(train), _to_grid(_mirror(train))]


def _lane(il, sign):
    """Tải làn 9,3 kN/m chỉ trên đoạn cùng dấu (tích phân hình thang)."""
    part = [max(v, 0.0) if sign > 0 else min(v, 0.0) for v in il]
    return LANE_LOAD * DX * (sum(part) - 0.5 * (part[0] + part[-1]))


def _effects(il, sign, trains, two_truck):
    trk = max((vehicle_extreme(il, t, sign) for t in trains["truck"]), key=lambda v: v * sign)
    tdm = max((vehicle_extreme(il, t, sign) for t in trains["tandem"]), key=lambda v: v * sign)
    lane = _lane(il, sign)
    f = 1 + IM["normal"] / 100
    veh = trk if trk * sign >= tdm * sign else tdm
    r = dict(truck=trk, tandem=tdm, lane=lane, vehicle=veh,
             governing="Xe tải" if veh is trk else "Tandem", case="1 xe")
    r["total"] = veh * f + lane
    if two_truck:
        two = FACTOR_TWO_TRUCKS * max((vehicle_extreme(il, t, sign) for t in trains["two"]),
                                      key=lambda v: v * sign)
        r.update(two_trucks=two, lane_90=FACTOR_TWO_TRUCKS * lane)
        t2 = two * f + r["lane_90"]
        if t2 * sign > r["total"] * sign:
            r.update(total=t2, vehicle=two, governing="90% hai xe tải", case="90% hai xe")
    return r


def _fatigue(il, trains):
    """Mỏi — Điều 6.1.4.1: một xe tải, trục 145 kN cách 9 m, không làn, không m.
    Biên độ = M+ lớn nhất − M− nhỏ nhất; range_im đã nhân (1 + IM mỏi/100)."""
    pos = max(vehicle_extreme(il, t, +1) for t in trains)
    neg = min(vehicle_extreme(il, t, -1) for t in trains)
    return dict(pos=pos, neg=neg, range=pos - neg, range_im=(pos - neg) * (1 + IM["fatigue"] / 100))


def _negative_zone(beam, x):
    """x nằm giữa hai điểm uốn ngược chiều khi tải rải đều trên mọi nhịp (M < 0)."""
    n = _idx(beam.L)
    m = sum(beam.moment(k * DX, x) for k in range(n + 1))
    return len(beam.inner) > 0 and m < -1e-9


def hl93_continuous(spans, axle_factor=1.0, per_span=10):
    """Đường bao HL-93 một làn cho dầm liên tục. Trả về dict:
    sections (tại các điểm chia per_span của mỗi nhịp: pos, neg),
    supports (mô men âm tại gối giữa), reactions (mọi gối), shears (mép gối)."""
    beam = _Beam(spans)
    trains = dict(truck=_truck_trains(axle_factor), tandem=_tandem_trains(axle_factor),
                  two=_two_truck_trains(axle_factor))
    fat_trains = _truck_trains(axle_factor, TRUCK_REAR_SPACING_FATIGUE)
    sections = []
    for j, s in enumerate(spans):
        x0 = beam.sup[j]
        for i in range(per_span + 1):
            if j > 0 and i == 0:
                continue
            x = x0 + s * i / per_span
            _, il = influence_line(spans, "M", x)
            sections.append(dict(span=j + 1, x=x,
                                 pos=_effects(il, +1, trains, False),
                                 neg=_effects(il, -1, trains, _negative_zone(beam, x)),
                                 fatigue=_fatigue(il, fat_trains)))
    supports = []
    for k, x in enumerate(beam.inner, start=1):
        sec = next(s for s in sections if abs(s["x"] - x) < 1e-9)
        supports.append(dict(index=k, x=x, neg=sec["neg"]))
    supports = [dict(index=0, x=0.0, neg=None)] + supports + [dict(index=len(spans), x=beam.L, neg=None)]
    reactions = []
    for k in range(len(spans) + 1):
        _, il = influence_line(spans, "R", k)
        interior = 0 < k < len(spans)
        r = _effects(il, +1, trains, interior)
        if not interior:
            for key in ("two_trucks", "lane_90"):
                r.pop(key, None)
        reactions.append(r)
    shears = []
    for k, x in enumerate(beam.sup):
        row = dict(index=k, x=x)
        if k > 0:
            _, il = influence_line(spans, "V", x - _EPS)
            row["left"] = _effects(il, -1, trains, False)
        if k < len(spans):
            _, il = influence_line(spans, "V", x + _EPS)
            row["right"] = _effects(il, +1, trains, False)
        shears.append(row)
    return dict(spans=list(spans), supports_x=beam.sup, sections=sections, supports=supports,
                reactions=reactions, shears=shears, im=IM["normal"])
