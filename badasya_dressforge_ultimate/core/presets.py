
from .utils import clamp, even

FABRIC_PRESETS = {
    "SILK":   dict(quality=14, tension=6,  compression=6,  shear=4, bending=0.22, friction=2.0),
    "COTTON": dict(quality=16, tension=10, compression=10, shear=6, bending=0.45, friction=4.0),
    "DENIM":  dict(quality=18, tension=18, compression=18, shear=8, bending=0.70, friction=6.0),
    "LEATHER":dict(quality=20, tension=22, compression=22, shear=10,bending=0.85, friction=8.0),
    "KNIT":   dict(quality=16, tension=8,  compression=8,  shear=5, bending=0.35, friction=3.0),
}

SILHOUETTE_PRESETS = {
    "PRINCESS": dict(
        fabric="SILK", neckline="U", neckline_depth=0.10, neckline_width=0.55,
        sleeve_type="SHORT", sleeve_len=0.22, sleeve_width=0.45,
        waist=0.70, hip=0.95, length=1.05, waist_height=0.22,
        flare=1.6, panels=20, use_train=False, train_len=0.0, train_curve=0.6, corset="SOFT"
    ),
    "MERMAID": dict(
        fabric="LEATHER", neckline="V", neckline_depth=0.14, neckline_width=0.50,
        sleeve_type="NONE", sleeve_len=0.00, sleeve_width=0.45,
        waist=0.68, hip=0.98, length=1.20, waist_height=0.24,
        flare=0.6, panels=16, use_train=True, train_len=0.6, train_curve=0.5, corset="BONED"
    ),
    "BALL_GOWN": dict(
        fabric="SILK", neckline="STRAPLESS", neckline_depth=0.16, neckline_width=0.70,
        sleeve_type="NONE", sleeve_len=0.00, sleeve_width=0.50,
        waist=0.72, hip=1.02, length=1.15, waist_height=0.23,
        flare=2.1, panels=24, use_train=True, train_len=0.8, train_curve=0.7, corset="SOFT"
    ),
    "MAID_CLASSIC": dict(
        fabric="COTTON", neckline="U", neckline_depth=0.06, neckline_width=0.45,
        sleeve_type="LONG", sleeve_len=0.55, sleeve_width=0.42,
        waist=0.70, hip=0.95, length=0.70, waist_height=0.22,
        flare=1.0, panels=12, use_train=False, train_len=0.0, train_curve=0.6, corset="OFF"
    ),
}

def sanitize_props(p):
    p.panels = even(p.panels, base=2, min_v=6)
    if p.neckline == "STRAPLESS":
        p.sleeve_type = "NONE"; p.sleeve_len = 0.0
    if p.sleeve_type == "NONE":
        p.sleeve_len = 0.0
    if not p.use_train:
        p.train_len = 0.0
    p.neckline_depth = float(max(0.0, min(0.25, p.neckline_depth)))
    p.neckline_width = float(max(0.3, min(0.8,  p.neckline_width)))
    p.flare = float(max(0.25, min(2.5, p.flare)))
    if p.silhouette == "MAID_CLASSIC":
        p.length = float(max(0.55, min(0.85, p.length)))
        p.flare = max(0.8, float(p.flare))
        p.panels = even(12)
