# Optimizaciones Realizadas

## Mejoras de Rendimiento

1. **Constantes Pre-calculadas**
   - `GRID_OFFSET_Y_END`: Calculada una vez para evitar cálculos repetidos
   - `GRID_BORDER_COLOR`, `GRID_BORDER_WIDTH`, `BLOCK_BORDER_COLOR`, `BLOCK_BORDER_WIDTH`, `DROP_PREVIEW_COLOR`, `DROP_PREVIEW_BORDER_COLOR`: Constantes para evitar cálculos repetidos

2. **Optimización de Métodos**
   - `Piece.rotate()`: Eliminado return innecesario
   - `Tetris.draw()`: Uso de constantes pre-calculadas para bordes
   - `Tetris.draw_drop_preview()`: Uso de constantes para colores

3. **Reducción de Cálculos**
   - `GRID_OFFSET_Y_END` calculada en __init__ para evitar cálculos en cada frame
   - Colores y anchos de bordes definidos como constantes globales

4. **Mejora de Código**
   - Eliminación de redundancias en cálculos de posiciones
   - Uso de variables locales para accesos frecuentes
   - Simplificación de condiciones

## Resultado

El código ahora es más eficiente con:
- Menos cálculos en tiempo de ejecución
- Mejor uso de memoria
- Código más limpio y mantenible
- Mismas funcionalidades con mejor rendimiento