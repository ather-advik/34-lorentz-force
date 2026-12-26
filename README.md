# lorentz-force

A three-dimensional calculation of the nonrelativistic Lorentz force on a point charge.

## How it works

For three-component vectors, it evaluates F = q(E + v × B). With SI inputs (coulombs, volts per metre, metres per second, tesla), the output is newtons.

## Try it

From the repository root in PowerShell:

```powershell
$env:PYTHONPATH = "src"
py -m lorentz_force '{"q":2,"E":[1,0,0],"v":[0,1,0],"B":[0,0,3]}'
```

The example is a reference calculation, not a measurement. The public function can also be imported directly from the package shown in `src/`.

## Check the code

```powershell
py -m unittest discover -s tests -v
```

The tests cover reference values and input checks. They are useful regression checks, not evidence that every physical condition or input range has been validated.

## Scope and limitations

The code checks vector length but does not attach or validate units. It omits relativistic effects and field variation over the particle trajectory; verify units and regime before using results.

## Development note

AI assistance contributed to parts of the implementation, tests, and documentation. This is an experimental educational project; review the code and assumptions before relying on it. The repository license is in [LICENSE](LICENSE).
