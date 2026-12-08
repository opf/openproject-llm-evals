Project team members and risk managers need a way to create and register new risks with likelihood and impact so the project can proactively assess and monitor potential threats.

Here's the rough breakdown of what we need:
- Risks should be a brand-new data type, with journalizing turned on for all attributes.
- When creating a risk, it needs:
  - Title (mandatory)
  - description
  - Owner
  - Category (admin-configurable Enumeration)
  - Likelihood (1–5, mandatory)
  - Impact (1–5, mandatory)
  - Level calculated as `Likelihood x Impact`
- Also need residual likelihood and impact on risks. Right now just assume those are updated manually—later on they'll be derived from action items (like treatments).
- Support custom fields on risks, sorted by their custom order.
- Visibility/permissions: only project members with create/edit permissions for risks should see this feature.
- Out of scope: anything other than 5x5 levels for modeling risks.

Translation notes / key terms to keep in mind:

<figure class="table op-uc-figure_align-center op-uc-figure"><table class="op-uc-table"><thead class="op-uc-table--head"><tr class="op-uc-table--row"><th class="op-uc-table--cell op-uc-table--cell_head"><p class="op-uc-p">EN</p></th><th class="op-uc-table--cell op-uc-table--cell_head"><p class="op-uc-p">DE</p></th><th class="op-uc-table--cell op-uc-table--cell_head"><p class="op-uc-p">FR</p></th><th class="op-uc-table--cell op-uc-table--cell_head"><p class="op-uc-p">ES</p></th></tr></thead><tbody><tr class="op-uc-table--row"><td class="op-uc-table--cell"><p class="op-uc-p">Risk</p></td><td class="op-uc-table--cell"><p class="op-uc-p">Risiko</p></td><td class="op-uc-table--cell"><p class="op-uc-p"><br data-cke-filler="true"></p></td><td class="op-uc-table--cell"><p class="op-uc-p"><br data-cke-filler="true"></p></td></tr><tr class="op-uc-table--row"><td class="op-uc-table--cell"><p class="op-uc-p">Likelihood</p></td><td class="op-uc-table--cell"><p class="op-uc-p">Eintrittswahrscheinlichkeit</p></td><td class="op-uc-table--cell"><p class="op-uc-p"><br data-cke-filler="true"></p></td><td class="op-uc-table--cell"><p class="op-uc-p"><br data-cke-filler="true"></p></td></tr><tr class="op-uc-table--row"><td class="op-uc-table--cell"><p class="op-uc-p">Impact</p></td><td class="op-uc-table--cell"><p class="op-uc-p">Auswirkung</p></td><td class="op-uc-table--cell"><p class="op-uc-p"><br data-cke-filler="true"></p></td><td class="op-uc-table--cell"><p class="op-uc-p"><br data-cke-filler="true"></p></td></tr><tr class="op-uc-table--row"><td class="op-uc-table--cell"><p class="op-uc-p">Owner</p></td><td class="op-uc-table--cell"><p class="op-uc-p">Verantwortlich(?)</p></td><td class="op-uc-table--cell"><p class="op-uc-p"><br data-cke-filler="true"></p></td><td class="op-uc-table--cell"><p class="op-uc-p"><br data-cke-filler="true"></p></td></tr><tr class="op-uc-table--row"><td class="op-uc-table--cell"><p class="op-uc-p">Residual risk</p></td><td class="op-uc-table--cell"><p class="op-uc-p">Restrisiko(-Level?)</p></td><td class="op-uc-table--cell"><p class="op-uc-p"><br data-cke-filler="true"></p></td><td class="op-uc-table--cell"><p class="op-uc-p"><br data-cke-filler="true"></p></td></tr></tbody></table></figure><br>