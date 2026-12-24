from __future__ import annotations

def solve(q,E,v,B):
    if not(len(E)==len(v)==len(B)==3): raise ValueError("three-vectors required")
    cross=[v[1]*B[2]-v[2]*B[1],v[2]*B[0]-v[0]*B[2],v[0]*B[1]-v[1]*B[0]]
    return [q*(E[i]+cross[i]) for i in range(3)]
