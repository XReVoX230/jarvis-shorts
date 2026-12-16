# Üçüncü parti kaynaklar (güvenlik kontrolünden geçti, 16 Aralık 2026)

Bu klasördeki her şey açık lisanslı. Lisans dosyaları kendi klasörlerinde. Kopyalandıkları sürüm aşağıda.

| Klasör | Kaynak | Sürüm (commit) | Lisans | Ne aldık / neyi bilerek almadık |
|---|---|---|---|---|
| blender-skills | github.com/arjun988/blender-skills (~8,2 bin yıldız) | 7b6c2b1 | MIT | 95 Blender skill'i (animasyon, kamera, ışık, iskelet, render, stiller). `meshy-3d` paralı API istediği için alınmadı. Kod yok, sadece talimat metni. |
| claude-animated-shorts | github.com/mromidev/claude-animated-shorts (~7 bin) | e3b817b | MIT | SKILL.md, stil rehberi, 7 ölçüm raporu (kamera, hareket, ışık, renk...), kod şablonları. Başka yapımcıların videolarından alınmış örnek kareler (`references/frames`, `references/sheets`) telif nedeniyle ALINMADI. |
| claude-animation-skills | github.com/artemnovitckii/claude-animation-skills (~2,9 bin) | e225238 | MIT (yazı tipleri OFL) | 16 animasyon stili (low-poly, Kurzgesagt, Sims...) ve ortak araçlar. `npm` paketleri kopyalanmadı; gerektiğinde kurulur. |

Kopyalanmayanlar:
- **OpenMontage** (AGPL-3.0): kodu bu depoya girmez; belgesel modunda GitHub her seferinde ayrı klasöre indirir (sabit sürüm 5e978c7).
- **Motion Canvas, react-three-fiber**: npm kütüphanesi; kullanırken `npm install` ile gelir.
- **mcp-for-blender**: bilgisayarda açık bir Blender gerektirir; bu depoya ait değil.

Güvenlik kontrolü: internete gizlice bağlanan, başka program çalıştıran ya da anahtar isteyen kod arandı. Sadece claude-animation-skills'in kurulum betiği npm'den paket indiriyor (normal) ve blender-skills'in alınmayan `meshy-3d` skill'i paralı API anahtarı istiyordu.
