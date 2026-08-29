# .ai-plans/ — roadmap y avances del proyecto

Convención tomada de los proyectos con workflow multi-agente (arkadia), adaptada
a un proyecto individual sin tickets ni roles separados: acá no hay
`product-owner.md` / `core-expert.md` por hito, solo `plan.md`.

- **`ROADMAP.md`** — vista general: qué hitos existen, su estado, y qué falta.
  Es el punto de entrada; empezá por ahí.
- **`<hito>/plan.md`** — un folder por bloque de trabajo (feature, decisión de
  arquitectura, fix grande). Documenta objetivo, alcance y una bitácora de
  avances con fecha.
- **`_template/plan.md`** — copiar al crear un hito nuevo.

## Cómo agregar un hito nuevo

```bash
cp -r .ai-plans/_template .ai-plans/<nombre-corto-del-hito>
```

Completá el `plan.md`, y agregá la fila correspondiente en `ROADMAP.md`.
