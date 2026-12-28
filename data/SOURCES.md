# Sources

| Figure | Numbers | Source |
| :-- | :-- | :-- |
| `banner`, `layout`, `grains`, `tile-season` | `wheat-1910.csv`: grain yield in pounds on 500 equal plots, 20 rows by 25 columns. `grains` shows all 500. The others use the first 24 columns, and each of their 60 plots is the mean of 4 by 2 neighbours. In the banner the colour and height of the crop follow the yield. The first layout is the median of 1001 random ones by how unevenly it shares the soil, then the best swap is made until all varieties are within 0.1% of the field mean. | Mercer, W. B. and Hall, A. D. (1911). The experimental error of field trials. *Journal of Agricultural Science* 4, 107–132. Copied from the R package [agridat](https://github.com/kwstat/agridat) (MIT) |
| `dates` | Days 40, 60, 70, 90 and 140. The plants are sketches. | Example 2A in [SpatioTemporal](https://github.com/lunganlungpg/SpatioTemporal) |
| `seeds` | 480 seeds in the ratio 3:1:2:1:1 | Comparison graph (b) in [Max-min-Design](https://github.com/lunganlungpg/Max-min-Design) |

The name is set in Young Serif (SIL Open Font License 1.1).
