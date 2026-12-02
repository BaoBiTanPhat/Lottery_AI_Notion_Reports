# FU-496 · UI1012 — sửa lỗi HIỂN THỊ rõ ràng (chỉ frontend, chỉ cây làm việc local)

- **Phạm vi:** 6 tệp `web/frontend/` — `index.html` · `app.js` · `accuracy.js` · `accuracy.html` · `user-view.html` · `user-view.js`.
  `model-names.js` và `pnl-tracker.html` **không sửa** (lý do ở cuối tệp).
> *(một dòng về vận hành / an toàn máy chủ — chỉ ghi ở kho riêng)*
- **Số dòng** = số dòng của tệp **sau khi sửa**. «Mục» = số mục trong yêu cầu FU-496 (1 danh sách model hiện hành · 2 «Model tốt nhất» ·
  3 gpt-oss-120b ở Legacy · 4 lịch sử mặc định · 5 chú giải «DĐ SAU KQ» · 6 hai cột ngược /app · 7 sao xếp hạng combo-super).
- **Đội chính thức dùng làm chuẩn** (QD-087/QD-088, từ 01/12/2026, 10 phiếu/miền): meta-learning · xgboost · random-forest · lstm · smart-ml ·
  smart-ensemble · combo-super · claude-opus-4-6 · gemini-2.5-flash · gpt-oss-120b. `combo-no-token` vẫn chạy nhưng không bỏ phiếu.

---

## 1. `web/frontend/index.html` (/app)

### 1.1 `index.html:449-456` — ô chọn model `#aiModelSelect`, nhóm AI · **mục 1, 7**

TRƯỚC (`HEAD:449-457`):
```html
          <optgroup label="🔥 AI Models (V5.9.15)">
            <option value="gpt-5-mini" data-name-suffix="⭐⭐⭐⭐⭐">gpt-5-mini</option>
            <option value="claude-sonnet-4-6" data-name-suffix="⭐⭐⭐⭐⭐">claude-sonnet-4-6</option>
            <option value="gemini-2.5-flash" data-name-suffix="⭐⭐⭐⭐">gemini-2.5-flash</option>
            <option value="claude-opus-4-6" data-name-suffix="⭐⭐⭐⭐⭐">claude-opus-4-6</option>
            <option value="gemini-2.5-pro" data-name-suffix="⭐⭐⭐⭐">gemini-2.5-pro</option>
            <option value="deepseek-reasoner" data-name-suffix="⭐⭐⭐⭐">deepseek-reasoner</option>
            <option value="gpt-5.4" data-name-suffix="⭐⭐⭐">gpt-5.4</option>
          </optgroup>
```
SAU:
```html
          <!-- FU-496 (V11224): chỉ liệt kê model đang chạy. AI = 3 phiếu chính thức (QD-087/QD-088);
               đã rút khỏi danh sách: gpt-5-mini · claude-sonnet-4-6 · gemini-2.5-pro · deepseek-reasoner · gpt-5.4.
               Gỡ mọi sao xếp hạng viết tay (data-name-suffix ⭐) — QD-085: không model nào hơn chọn ngẫu nhiên. -->
          <optgroup label="🔥 AI chính thức">
            <option value="claude-opus-4-6">claude-opus-4-6</option>
            <option value="gemini-2.5-flash">gemini-2.5-flash</option>
            <option value="gpt-oss-120b">gpt-oss-120b</option>
          </optgroup>
```
Ghi chú: claude-opus-4-6 đứng đầu vì `initializeModelSelector()` (app.js) rơi về `options[0]` khi model lưu trong `localStorage` không còn trong danh sách.

### 1.2 `index.html:462-469` — `#aiModelSelect`, nhóm «🧠 Advanced Modes» · **mục 7** (gỡ sao của combo-super; gỡ luôn sao các model còn lại cùng ô — cùng loại xếp hạng viết tay, QD-085)

TRƯỚC (`HEAD:463-470`):
```html
            <option value="combo-super" data-name-suffix="⭐⭐⭐⭐⭐">combo-super</option>
            <option value="combo-no-token" data-name-suffix="⭐⭐⭐⭐">combo-no-token</option>
            <option value="smart-ensemble" data-name-suffix="⭐⭐⭐⭐">smart-ensemble</option>
            <option value="xgboost" data-name-suffix="⭐⭐⭐">xgboost</option>
            <option value="smart-ml" data-name-suffix="⭐⭐⭐">smart-ml</option>
            <option value="meta-learning" data-name-suffix="⭐⭐⭐">meta-learning</option>
            <option value="lstm" data-name-suffix="⭐⭐">lstm</option>
            <option value="random-forest" data-name-suffix="⭐⭐">random-forest</option>
```
SAU:
```html
            <option value="combo-super">combo-super</option>
            <option value="combo-no-token">combo-no-token</option>
            <option value="smart-ensemble">smart-ensemble</option>
            <option value="xgboost">xgboost</option>
            <option value="smart-ml">smart-ml</option>
            <option value="meta-learning">meta-learning</option>
            <option value="lstm">lstm</option>
            <option value="random-forest">random-forest</option>
```

### 1.3 `index.html:833-856` — ô lọc lịch sử `#filterAIModel` · **mục 1**

TRƯỚC (`HEAD:834-852`):
```html
              <option value="">Tất cả model</option>
              <option value="gpt-5-mini">gpt-5-mini</option>
              <option value="claude-sonnet-4-6">claude-sonnet-4-6</option>
              <option value="gemini-2.5-flash">gemini-2.5-flash</option>
              <option value="claude-opus-4-6">claude-opus-4-6</option>
              <option value="gemini-2.5-pro">gemini-2.5-pro</option>
              <option value="deepseek-reasoner">deepseek-reasoner</option>
              <option value="gpt-5.4">gpt-5.4</option>
              <!-- wan-2.7 REGISTERED_ONLY — hidden from active runtime filter -->
              <!-- pplx-embed-v1 REGISTERED_ONLY — hidden from active runtime filter -->
              <option value="combo-super">combo-super</option>
              <option value="combo-no-token">combo-no-token</option>
              <option value="smart-ensemble">smart-ensemble</option>
              <option value="meta-learning">meta-learning</option>
              <option value="lstm">lstm</option>
              <option value="xgboost">xgboost</option>
              <option value="random-forest">random-forest</option>
              <option value="smart-ml">smart-ml</option>
            </select>
```
SAU:
```html
              <option value="">Tất cả model</option>
              <!-- FU-496 (V11224): phần trên = model đang chạy (thêm gpt-oss-120b); model đã rút chỉ còn
                   trong nhóm «Đã ngừng — chỉ xem lịch sử» để lọc dòng cũ, không trình bày như model hiện hành. -->
              <option value="claude-opus-4-6">claude-opus-4-6</option>
              <option value="gemini-2.5-flash">gemini-2.5-flash</option>
              <option value="gpt-oss-120b">gpt-oss-120b</option>
              <!-- wan-2.7 REGISTERED_ONLY — hidden from active runtime filter -->
              <!-- pplx-embed-v1 REGISTERED_ONLY — hidden from active runtime filter -->
              <option value="combo-super">combo-super</option>
              <option value="combo-no-token">combo-no-token</option>
              <option value="smart-ensemble">smart-ensemble</option>
              <option value="meta-learning">meta-learning</option>
              <option value="lstm">lstm</option>
              <option value="xgboost">xgboost</option>
              <option value="random-forest">random-forest</option>
              <option value="smart-ml">smart-ml</option>
              <optgroup label="Đã ngừng — chỉ xem lịch sử">
                <option value="gpt-5-mini">gpt-5-mini</option>
                <option value="claude-sonnet-4-6">claude-sonnet-4-6</option>
                <option value="gemini-2.5-pro">gemini-2.5-pro</option>
                <option value="deepseek-reasoner">deepseek-reasoner</option>
                <option value="gpt-5.4">gpt-5.4</option>
              </optgroup>
            </select>
```

### 1.4 `index.html:908-916` — chú giải nhìn thấy được cho cột «DĐ Sau KQ» · **mục 5**

TRƯỚC: không có (chèn mới giữa `</div>` của `#sampleWarning` và `<div class="table-scroll-wrapper">`).

SAU:
```html
        <!-- FU-496 (V11224): chú giải cột «DĐ Sau KQ» — gốc câu hỏi owner 01/12 23:58:12 (ô MT trống). -->
        <div
          id="ddSauKqNote"
          style="font-size: 0.72rem; color: var(--text-muted); margin-bottom: 0.4rem"
        >
          ℹ️ Cột «DĐ Sau KQ» ở Miền Trung: từ 01/07 (V10766) không còn dự đoán lại sau KQ Miền Nam cho nhóm
          model không gọi API (4 ML · smart-ml · smart-ensemble · combo-no-token) ⇒ ô trống ở các dòng đó là
          đúng thiết kế, không phải lỗi.
        </div>
```
Căn cứ: `web/backend/scheduler.py:6168-6175` (`_V10766_SKIP_MT_REPREDICT = True`, «AI chain MT (_run_ai_predict_job) KHÔNG đổi») và
`s02_db_vps_readonly.out.txt` P5/P6 (MT nhóm ML/AGG: `DD_SAU_GACH` từ 07/2026; 7 dòng `rerun_post_mn` mỗi ngày tới 01/07, từ 02/07 thành `auto_daily`
pre NULL). AI và combo-super ở MT vẫn chạy sau KQ MN (`ai_chain`) nên vẫn có số ở cột này — câu chú giải chỉ nói nhóm không gọi API.

### 1.5 `index.html:926` — tooltip tiêu đề cột «DĐ Sau KQ 🔄» · **mục 5**

TRƯỚC (`HEAD:913`):
```html
                <th title="Bạch Thủ CHÍNH (số mạnh nhất) + số phụ tham khảo — dự đoán sau khi có KQ miền trước (V6.8)">DĐ Sau KQ 🔄</th>
```
SAU:
```html
                <th title="Bạch Thủ CHÍNH (số mạnh nhất) + số phụ tham khảo — dự đoán sau khi có KQ miền trước (V6.8). Miền Trung: từ 01/07 (V10766) không còn dự đoán lại sau KQ Miền Nam cho nhóm model không gọi API (4 ML · smart-ml · smart-ensemble · combo-no-token) ⇒ ô trống ở các dòng MT đó là đúng thiết kế.">DĐ Sau KQ 🔄</th>
```

### 1.6 `index.html:1108` — số phiên bản chống cache cho `app.js` (app.js đổi ở mục 1 · 4) · hỗ trợ

TRƯỚC (`HEAD:1095`):
```html
    <script src="app.js?v=20260705-v10781-displayname"></script>
```
SAU:
```html
    <script src="app.js?v=20261202-v11224-fu496"></script>
```

---

## 2. `web/frontend/app.js` (/app)

### 2.1 `app.js:32-33` — model mặc định khi chưa có `localStorage` · **mục 1**

TRƯỚC (`HEAD:32-33`):
```js
// Selected AI model
let selectedAIModel = localStorage.getItem('selectedAIModel') || 'gpt-5-mini';
```
SAU:
```js
// Selected AI model — FU-496 (V11224): mặc định là model trong đội chính thức (QD-087); gpt-5-mini đã rút
let selectedAIModel = localStorage.getItem('selectedAIModel') || 'claude-opus-4-6';
```
Ghi chú: với người chưa có `localStorage`, `initializeModelSelector()` vẫn ưu tiên `default_ai_model` của máy chủ (= `gemini-2.5-flash` theo
`docs/phien_20261202/v11221/soat_trang/settings_search_filter/q1_settings_db.out.txt:23`, cũng là AI chính thức). Giá trị trên là dự phòng khi gọi
`/api/settings/system` lỗi.

### 2.2 `app.js:1727-1732` — điều kiện ẩn dòng mặc định của bảng lịch sử · **mục 4**

TRƯỚC (`HEAD:1727-1729`):
```js
    tbody.innerHTML = predictions.map(p => {
        const isTop = isTopModel(p.ai_model, p.target_region);
        const hideRow = !isTop && !showAllModels;
```
SAU:
```js
    // FU-496 (V11224): đang lọc đích danh một model ⇒ không ẩn dòng nào của model đó
    const explicitModelFilter = document.getElementById('filterAIModel')?.value || '';
    tbody.innerHTML = predictions.map(p => {
        const inRoster = isRosterModel(p.ai_model);
        const canHide = !inRoster && !explicitModelFilter;
        const hideRow = canHide && !showAllModels;
```
Ghi chú: `explicitModelFilter` để khi chọn đích danh một model không thuộc đội (vd combo-no-token, hay model ở nhóm «Đã ngừng») bảng không
trống trơn.

### 2.3 `app.js:1880` — lớp/kiểu của dòng bảng lịch sử · **mục 4**

TRƯỚC (`HEAD:1877`):
```js
            <tr class="${rowClass}${isTop ? '' : ' hidden-model-row'}" style="${hideRow ? 'display:none' : ''}${isTop ? '' : ';opacity:0.55'}${isShadowEval ? ';background:rgba(139,92,246,0.04)' : ''}">
```
SAU:
```js
            <tr class="${rowClass}${canHide ? ' hidden-model-row' : ''}" style="${hideRow ? 'display:none' : ''}${inRoster ? '' : ';opacity:0.55'}${isShadowEval ? ';background:rgba(139,92,246,0.04)' : ''}">
```

### 2.4 `app.js:2013-2016` — bỏ gọi `/api/top-models` (hết dùng sau 2.5) · **mục 4**

TRƯỚC (`HEAD:2010-2015`):
```js
(async function initModelWarnings() {
    await fetchModelWarnings();
    await fetchTopModels();
    setInterval(fetchModelWarnings, 10 * 60 * 1000);
    setInterval(fetchTopModels, 10 * 60 * 1000);
})();
```
SAU:
```js
(async function initModelWarnings() {
    await fetchModelWarnings();
    setInterval(fetchModelWarnings, 10 * 60 * 1000);
})();
```

### 2.5 `app.js:2018-2034` — thay khối «V5.9.11: Top-3 Model Filtering» bằng đội chính thức · **mục 4**

TRƯỚC (`HEAD:2017-2049`):
```js
// ============ V5.9.11: Top-3 Model Filtering ============
let topModelsCache = null;
let showAllModels = false;
let _topModelsUnion = new Set(); // union of top models across ALL regions

async function fetchTopModels() {
    try {
        const resp = await fetch(`${API_BASE}/api/top-models?top_n=3&days=7`);
        const data = await resp.json();
        if (data.success) {
            topModelsCache = data.regions;
            // Build union of top models across all regions
            _topModelsUnion = new Set();
            for (const region of Object.keys(topModelsCache)) {
                for (const m of topModelsCache[region].top) {
                    _topModelsUnion.add(m);
                }
            }
        }
    } catch (err) {
        console.error('Failed to fetch top models:', err);
    }
}

function isTopModel(aiModel, region) {
    // If no cache yet → show everything
    if (!topModelsCache) return true;
    // Check if model is in top-3 FOR THIS SPECIFIC REGION
    if (topModelsCache[region] && topModelsCache[region].top.includes(aiModel)) return true;
    // ALSO check if model is in the union of top models (any region)
    // This prevents hiding a model that is top-3 in another region
    return _topModelsUnion.has(aiModel);
}
```
SAU:
```js
// ============ FU-496 (V11224): mặc định hiện ĐỦ đội bỏ phiếu chính thức ============
// Thay khối «V5.9.11: Top-3 Model Filtering» (top-3 theo WR 7 ngày từ /api/top-models, hợp 3 miền).
// Cách cũ ẩn 3 AI chính thức + combo-super + smart-ensemble mà lại hiện glm-5.1 đã rút (soát V11221,
// s02 P9), và là xếp hạng theo WR trong khi không model nào hơn chọn ngẫu nhiên (QD-085).
// Nay: mặc định hiện 10 phiếu/miền QD-087/QD-088 (từ 01/12/2026); dòng model khác (combo-no-token không
// bỏ phiếu + model đã rút) ẩn, bấm «Hiện tất cả» để xem. Nguồn sự thật: model_registry
// .get_output_eligible_ids(miền) — đổi đội ⇒ sửa danh sách này cùng lúc.
const OFFICIAL_ROSTER_MODELS = new Set([
    'meta-learning', 'xgboost', 'random-forest', 'lstm',
    'smart-ml', 'smart-ensemble', 'combo-super',
    'claude-opus-4-6', 'gemini-2.5-flash', 'gpt-oss-120b'
]);
let showAllModels = false;

function isRosterModel(aiModel) {
    return OFFICIAL_ROSTER_MODELS.has(aiModel);
}
```

### 2.6 `app.js:2041-2043` — nhãn nút bật/tắt («ẩn model yếu» là xếp hạng) · **mục 4**

TRƯỚC (`HEAD:2056-2058`, dòng 1–2 có dấu cách cuối dòng):
```js
        btn.textContent = showAllModels 
            ? '🔼 Ẩn model yếu' 
            : `🔽 Hiện tất cả (${hiddenRows.length} ẩn)`;
```
SAU:
```js
        btn.textContent = showAllModels
            ? '🔼 Chỉ hiện đội chính thức'
            : `🔽 Hiện tất cả (${hiddenRows.length} ẩn)`;
```

---

## 3. `web/frontend/accuracy.js` (/accuracy)

### 3.1 `accuracy.js:11` — màu thanh cho gpt-oss-120b · **mục 3** (thẩm mỹ: trước đây rơi về màu mặc định `#A8C8A8` của «statistical»)

TRƯỚC: không có dòng (giữa `'claude-opus-4-6': '#c084fc',` và `'gemini-2.5-pro': '#2dd4bf',`).

SAU:
```js
    'gpt-oss-120b': '#f472b6',  // FU-496 (V11224): AI chính thức QD-087 — trước đây không có màu riêng
```

### 3.2 `accuracy.js:32-48` — nhóm đầu «TOP PICKS» → «AI chính thức», thêm gpt-oss-120b, bỏ gpt-5-mini · **mục 1, 3**

TRƯỚC (`HEAD:31-43`):
```js
// ============ DISPLAY POLICY CONFIG ============
// Matches final display policy: TOP PICKS → HYBRID WATCH → Advisory → No-Token → Watchlist → ML Components
const DISPLAY_POLICY = {
    groups: [
        {
            id: 'top-picks',
            label: '📌 TOP PICKS — Nhìn đầu tiên',
            icon: '⭐',
            collapsed: false,
            tooltip: 'Nhóm đầu theo observed WR. CI overlap → không phân biệt ai #1',
            models: ['gpt-5-mini', 'claude-opus-4-6', 'gemini-2.5-flash']
        },
```
SAU:
```js
// ============ DISPLAY POLICY CONFIG ============
// FU-496 (V11224): nhóm theo VAI TRÒ trong đội hiện hành, không theo hạng chất lượng (QD-085: không model
// nào hơn chọn ngẫu nhiên). AI = 3 phiếu chính thức QD-087/QD-088 (thêm gpt-oss-120b — trước đây rơi vào
// «Legacy / Archived»). Model đã rút (gpt-5-mini · claude-sonnet-4-6 · gemini-2.5-pro · deepseek-reasoner ·
// gpt-5.4 · glm-5.1 · grok · cohere · qwen3-coder) không còn trong nhóm nào ⇒ tự vào «📦 Legacy / Archived».
// Bỏ nhóm «AI Advisory» và «Watchlist» (smart-ml là phiếu chính thức ⇒ sang nhóm No-Token cùng smart-ensemble).
// Thứ tự: AI chính thức → HYBRID WATCH → No-Token → ML Components → Legacy
const DISPLAY_POLICY = {
    groups: [
        {
            id: 'ai-official',
            label: '🤖 AI chính thức — 3 phiếu/miền',
            icon: '🤖',
            collapsed: false,
            tooltip: 'Ba model AI bỏ phiếu chính thức (QD-087). Không model nào hơn chọn ngẫu nhiên (QD-085) — WR chênh nhau chưa có ý nghĩa thống kê',
            models: ['claude-opus-4-6', 'gemini-2.5-flash', 'gpt-oss-120b']
        },
```

### 3.3 `accuracy.js:58-65` — bỏ nhóm «AI Advisory» + «Watchlist» (toàn model đã rút, trừ smart-ml); smart-ml sang No-Token · **mục 1**

TRƯỚC (`HEAD:52-76`):
```js
        {
            id: 'ai-advisory',
            label: '▸ Thêm AI Advisory',
            icon: '🤖',
            collapsed: true,
            tooltip: 'Cross-check thêm nếu TOP PICKS không đồng thuận',
            models: ['claude-sonnet-4-6', 'gemini-2.5-pro', 'deepseek-reasoner']
        },
        {
            id: 'no-token',
            label: '▸ No-Token Cross-Check',
            icon: '🧬',
            collapsed: true,
            tooltip: 'Chạy sớm 04:00, không tốn API token. Dùng cross-check với AI',
            models: ['combo-no-token', 'smart-ensemble']
        },
        {
            id: 'watchlist',
            label: '▸ Watchlist',
            icon: '👁️',
            collapsed: true,
            tooltip: 'Advisory yếu hoặc chưa đủ data. Theo dõi, chưa dùng để chốt',
            models: ['smart-ml', 'gpt-5.4', 'glm-5.1', 'grok-4.20-multi-agent',
                     'cohere-rerank-4-pro', 'qwen3-coder']
        },
```
SAU:
```js
        {
            id: 'no-token',
            label: '▸ No-Token Cross-Check',
            icon: '🧬',
            collapsed: true,
            tooltip: 'Chạy sớm 04:00, không tốn API token. Dùng cross-check với AI',
            models: ['combo-no-token', 'smart-ensemble', 'smart-ml']
        },
```

### 3.4 `accuracy.js:75-84` — nhãn hạng viết tay → nhãn vai trò; bỏ nhãn của model đã rút · **mục 1, 3**

TRƯỚC (`HEAD:86-102`):
```js
    tierLabels: {
        'gpt-5-mini': '⭐ TOP TIER',
        'claude-opus-4-6': '⭐ TOP TIER',
        'gemini-2.5-flash': '✅ TIER 2',
        'combo-super': '🔄 HYBRID',
        'claude-sonnet-4-6': '✅ TIER 2',
        'gemini-2.5-pro': '✅ TIER 2',
        'deepseek-reasoner': '✅ TIER 2',
        'combo-no-token': '🧬 NO-TOKEN',
        'smart-ensemble': '🧬 NO-TOKEN',
        'smart-ml': '👁️ WATCHLIST',
        'gpt-5.4': '❓ ÍT DATA',
        'glm-5.1': '❓ ÍT DATA',
        'grok-4.20-multi-agent': '❓ ÍT DATA',
        'cohere-rerank-4-pro': '❓ ÍT DATA',
        'qwen3-coder': '❓ ÍT DATA',
        // 'qwen3.6-plus': HISTORICAL-ONLY — removed from active runtime
```
SAU:
```js
    // FU-496 (V11224): nhãn VAI TRÒ, không phải hạng (bỏ «⭐ TOP TIER» / «✅ TIER 2» viết tay — QD-085);
    // nhãn của model đã rút bỏ đi vì các model đó nay nằm ở nhóm Legacy (nhãn «📦 LEGACY»).
    tierLabels: {
        'claude-opus-4-6': '🤖 AI',
        'gemini-2.5-flash': '🤖 AI',
        'gpt-oss-120b': '🤖 AI',
        'combo-super': '🔄 HYBRID',
        'combo-no-token': '🧬 NO-TOKEN',
        'smart-ensemble': '🧬 NO-TOKEN',
        'smart-ml': '🧬 NO-TOKEN',
        // 'qwen3.6-plus': HISTORICAL-ONLY — removed from active runtime
```

### 3.5 `accuracy.js:266` và `accuracy.js:269` — đổi id nhóm theo 3.2 (giữ nguyên màu viền/nền) · **mục 3** (đi kèm)

TRƯỚC (`HEAD:283`, `HEAD:286`):
```js
        const borderColor = group.id === 'top-picks' ? 'rgba(251,191,36,0.3)' :
        const bgColor = group.id === 'top-picks' ? 'rgba(251,191,36,0.08)' :
```
SAU:
```js
        const borderColor = group.id === 'ai-official' ? 'rgba(251,191,36,0.3)' :
        const bgColor = group.id === 'ai-official' ? 'rgba(251,191,36,0.08)' :
```

---

## 4. `web/frontend/accuracy.html` (/accuracy)

### 4.1 `accuracy.html:687-708` — ô lọc `#filterModel` · **mục 1**

TRƯỚC (`HEAD:687-703`):
```html
                <option value="">Tất cả models</option>
                <option value="gpt-5-mini">gpt-5-mini</option>
                <option value="claude-sonnet-4-6">claude-sonnet-4-6</option>
                <option value="gemini-2.5-flash">gemini-2.5-flash</option>
                <option value="claude-opus-4-6">claude-opus-4-6</option>
                <option value="gemini-2.5-pro">gemini-2.5-pro</option>
                <option value="deepseek-reasoner">deepseek-reasoner</option>
                <option value="gpt-5.4">gpt-5.4</option>
                <option value="combo-super">combo-super</option>
                <option value="combo-no-token">combo-no-token</option>
                <option value="smart-ensemble">smart-ensemble</option>
                <option value="lstm">lstm</option>
                <option value="meta-learning">meta-learning</option>
                <option value="xgboost">xgboost</option>
                <option value="random-forest">random-forest</option>
                <option value="smart-ml">smart-ml</option>
            </select>
```
SAU:
```html
                <option value="">Tất cả models</option>
                <!-- FU-496 (V11224): phần trên = model đang chạy (thêm gpt-oss-120b); model đã rút chỉ còn
                     trong nhóm «Đã ngừng — chỉ xem lịch sử», không trình bày như model hiện hành. -->
                <option value="claude-opus-4-6">claude-opus-4-6</option>
                <option value="gemini-2.5-flash">gemini-2.5-flash</option>
                <option value="gpt-oss-120b">gpt-oss-120b</option>
                <option value="combo-super">combo-super</option>
                <option value="combo-no-token">combo-no-token</option>
                <option value="smart-ensemble">smart-ensemble</option>
                <option value="lstm">lstm</option>
                <option value="meta-learning">meta-learning</option>
                <option value="xgboost">xgboost</option>
                <option value="random-forest">random-forest</option>
                <option value="smart-ml">smart-ml</option>
                <optgroup label="Đã ngừng — chỉ xem lịch sử">
                    <option value="gpt-5-mini">gpt-5-mini</option>
                    <option value="claude-sonnet-4-6">claude-sonnet-4-6</option>
                    <option value="gemini-2.5-pro">gemini-2.5-pro</option>
                    <option value="deepseek-reasoner">deepseek-reasoner</option>
                    <option value="gpt-5.4">gpt-5.4</option>
                </optgroup>
            </select>
```

### 4.2 `accuracy.html:829` — số phiên bản chống cache cho `accuracy.js` · hỗ trợ

TRƯỚC (`HEAD:824`):
```html
    <script src="/accuracy.js"></script>
```
SAU:
```html
    <script src="/accuracy.js?v=20261202-v11224-fu496"></script>
```

---

## 5. `web/frontend/user-view.html` (/user-view)

### 5.1 `user-view.html:891-899` — ô chọn model `#uvModel`, nhóm AI · **mục 1**

TRƯỚC (`HEAD:891-900`):
```html
          <!-- V10781 PHẦN 2: label auto-fill từ registry SSOT (model-names.js) -->
          <optgroup label="AI Models">
            <option value="gpt-5-mini">gpt-5-mini</option>
            <option value="claude-sonnet-4-6">claude-sonnet-4-6</option>
            <option value="gemini-2.5-flash">gemini-2.5-flash</option>
            <option value="claude-opus-4-6">claude-opus-4-6</option>
            <option value="gemini-2.5-pro">gemini-2.5-pro</option>
            <option value="deepseek-reasoner">deepseek-reasoner</option>
            <option value="gpt-5.4">gpt-5.4</option>
          </optgroup>
```
SAU:
```html
          <!-- V10781 PHẦN 2: label auto-fill từ registry SSOT (model-names.js) -->
          <!-- FU-496 (V11224): chỉ model đang chạy — AI = 3 phiếu chính thức (QD-087/QD-088), thêm gpt-oss-120b;
               đã rút: gpt-5-mini (mặc định cũ, không có dòng official từ 01/08) · claude-sonnet-4-6 · gemini-2.5-pro ·
               deepseek-reasoner · gpt-5.4. -->
          <optgroup label="AI Models">
            <option value="claude-opus-4-6">claude-opus-4-6</option>
            <option value="gemini-2.5-flash">gemini-2.5-flash</option>
            <option value="gpt-oss-120b">gpt-oss-120b</option>
          </optgroup>
```

### 5.2 `user-view.html:1003-1021` — ô lọc lịch sử `#uvHistoryModel` (vốn thiếu cả claude-opus-4-6 lẫn gpt-oss-120b) · **mục 1**

TRƯỚC (`HEAD:1004-1016`):
```html
              <option value="">Tất cả model</option>
              <option value="gpt-5-mini">gpt-5-mini</option>
              <option value="claude-sonnet-4-6">claude-sonnet-4-6</option>
              <option value="gemini-2.5-flash">gemini-2.5-flash</option>
              <option value="combo-super">combo-super</option>
              <option value="combo-no-token">combo-no-token</option>
              <option value="smart-ensemble">smart-ensemble</option>
              <option value="xgboost">xgboost</option>
              <option value="smart-ml">smart-ml</option>
              <option value="meta-learning">meta-learning</option>
              <option value="lstm">lstm</option>
              <option value="random-forest">random-forest</option>
            </select>
```
SAU:
```html
              <option value="">Tất cả model</option>
              <!-- FU-496 (V11224): phần trên = model đang chạy (thêm claude-opus-4-6 · gpt-oss-120b vốn thiếu);
                   model đã rút chỉ còn trong nhóm «Đã ngừng — chỉ xem lịch sử». -->
              <option value="claude-opus-4-6">claude-opus-4-6</option>
              <option value="gemini-2.5-flash">gemini-2.5-flash</option>
              <option value="gpt-oss-120b">gpt-oss-120b</option>
              <option value="combo-super">combo-super</option>
              <option value="combo-no-token">combo-no-token</option>
              <option value="smart-ensemble">smart-ensemble</option>
              <option value="xgboost">xgboost</option>
              <option value="smart-ml">smart-ml</option>
              <option value="meta-learning">meta-learning</option>
              <option value="lstm">lstm</option>
              <option value="random-forest">random-forest</option>
              <optgroup label="Đã ngừng — chỉ xem lịch sử">
                <option value="gpt-5-mini">gpt-5-mini</option>
                <option value="claude-sonnet-4-6">claude-sonnet-4-6</option>
              </optgroup>
            </select>
```

### 5.3 `user-view.html:1032` — tooltip tiêu đề cột «DĐ sau KQ» · **mục 5**

TRƯỚC (`HEAD:1027`):
```html
                <th>DĐ sau KQ</th>
```
SAU:
```html
                <th title="Dự đoán sau khi có KQ miền trước. Miền Trung: từ 01/07 (V10766) không còn dự đoán lại sau KQ Miền Nam cho nhóm model không gọi API (4 ML · smart-ml · smart-ensemble · combo-no-token) ⇒ ô trống ở các dòng MT đó là đúng thiết kế.">DĐ sau KQ</th>
```

### 5.4 `user-view.html:1056` — số phiên bản chống cache cho `user-view.js` · hỗ trợ

TRƯỚC (`HEAD:1051`):
```html
    <script src="/user-view.js?v=20260705-v10781-displayname"></script>
```
SAU:
```html
    <script src="/user-view.js?v=20261202-v11224-fu496"></script>
```

---

## 6. `web/frontend/user-view.js` (/user-view)

### 6.1 `user-view.js:19-24` — model mặc định (ô chọn model bị CSS ẩn với mọi người ở `user-view.html:383` ⇒ người xem luôn dùng mặc định) · **mục 1**

TRƯỚC (`HEAD:19-21`):
```js
let uvModel = localStorage.getItem('uvSelectedModel')
    || localStorage.getItem('selectedAIModel')
    || 'gpt-5-mini';
```
SAU:
```js
// FU-496 (V11224): mặc định = model trong đội chính thức (QD-087). Mặc định cũ gpt-5-mini đã rút —
// không có dòng official từ 01/08 nên trang (ô chọn model bị ẩn với người xem) luôn báo «chưa có dự đoán».
const UV_DEFAULT_MODEL = 'claude-opus-4-6';
let uvModel = localStorage.getItem('uvSelectedModel')
    || localStorage.getItem('selectedAIModel')
    || UV_DEFAULT_MODEL;
```
Căn cứ «không có dòng official từ 01/08»: `s02_db_vps_readonly.out.txt` U2 (`gpt-5-mini` dòng official cuối = 2026-08-01) · U3 (0 dòng từ 01/11).

### 6.2 `user-view.js:27-34` — model lưu sẵn trong `localStorage` đã rút ⇒ về mặc định · **mục 1**

TRƯỚC (`HEAD:24-25`):
```js
document.addEventListener('DOMContentLoaded', async () => {
    document.getElementById('uvModel').value = uvModel;
```
SAU:
```js
document.addEventListener('DOMContentLoaded', async () => {
    const uvModelSelect = document.getElementById('uvModel');
    uvModelSelect.value = uvModel;
    // FU-496: model lưu từ trước không còn trong danh sách (đã rút) ⇒ quay về mặc định, không xem model đã rút
    if (uvModelSelect.value !== uvModel) {
        uvModel = UV_DEFAULT_MODEL;
        uvModelSelect.value = uvModel;
    }
```
Ghi chú: cùng cách `app.js:400-409` đã làm cho /app. Không đọc thêm trường `pred.*` nào ⇒ cổng `_v11042_kiem_status_khach.py` vẫn DAT.

### 6.3 `user-view.js:482-492` — xếp số vào «DĐ ban đầu» / «DĐ sau KQ» đúng như /app · **mục 6**

«Hai cột ngược /app» = nội dung hai cột «DĐ ban đầu» và «DĐ sau KQ» (tiêu đề hai trang cùng thứ tự). Dòng chạy sau KQ miền trước mà
`pre_result_numbers = []` (AI và combo-super `ai_chain` ở MT/MB; smart-ml · smart-ensemble · combo-super · combo-no-token `auto_daily` ở MN — s02 P4/P7):
/app (`app.js:1742-1756`, logic V17.15.3) để số ở «DĐ Sau KQ», /user-view lại để ở «DĐ ban đầu».

TRƯỚC (`HEAD:473-474`):
```js
        const initial = preNumbers.length ? preNumbers : numbers;
        const final = preNumbers.length ? numbers : [];
```
SAU:
```js
        // FU-496 (V11224): xếp số vào hai cột ĐÚNG như /app (app.js renderHistory, V17.15.3). Dòng chạy sau KQ
        // miền trước (ai_chain · rerun_post_* · fallback · context_integrity=clean) hoặc có pre_result_numbers
        // ⇒ số chính vào «DĐ sau KQ». Trước đây trang này đẩy các dòng đó (vd AI miền Trung, pre = []) sang
        // «DĐ ban đầu» — ngược với /app.
        const runSource = p.run_source || '';
        const isPostVerify = ['ai_chain', 'rerun_post_mn', 'rerun_post_mt', 'rerun_post_mb', 'fallback'].includes(runSource)
            || p.context_integrity === 'clean';
        const hasRepredict = (p.pre_result_numbers || null) !== null
            || (isPostVerify && runSource !== 'manual' && runSource !== 'shadow_auto_eval');
        const initial = preNumbers.length ? preNumbers : (hasRepredict ? [] : numbers);
        const final = hasRepredict ? numbers : [];
```
Ghi chú: phần lịch sử của /user-view hiện bị CSS ẩn (`user-view.html:383`) và `/api/predictions` chỉ cho admin (FU-438) ⇒ sửa này chưa
nhìn thấy được cho tới khi mở lại khối lịch sử; mã nay đã khớp /app.

---

## 7. Kiểm (chạy 02/12/2026 trên cây làm việc local)

| phép | kết quả |
|---|---|
| `node --check` app.js · accuracy.js · user-view.js · model-names.js | cả 4 OK (trước và sau) |
| `<script` = `</script>` | index.html 4/4 · user-view.html 2/2 · accuracy.html 3/3 · pnl-tracker.html 3/3 (không đổi) |
| `<select>` · `<optgroup>` · `<div>` cân | index 5/5 · 4/4 · 138/138 — user-view 3/3 · 3/3 · 29/29 — accuracy 6/6 · 1/1 · 56/56 |
| kiểu xuống dòng | index.html · accuracy.html giữ CRLF (0 LF lẻ); 4 tệp còn lại giữ LF — không lẫn |
| `python web/backend/_v11042_kiem_status_khach.py` | `STATUS_KHACH_V11042=DAT` trước và sau (user-view.js vẫn đọc 8 trường `pred.*`) |
| bộ thử hành vi (nạp CHÍNH app.js · user-view.js · accuracy.js vào Node + DOM giả, dòng dạng s02 P4/P7) | **sau sửa: ĐẠT mọi phép** · **chạy trên `HEAD`: TRƯỢT 20 phép** (vd «/app ban-đầu=false sau=true · /user-view ban-đầu=true sau=false» với AI MT `ai_chain`; mặc định /user-view = gpt-5-mini; gpt-oss-120b ở Legacy) |
| bộ kiểm cấu trúc 5 ô chọn model (html.parser) | **sau sửa: ĐẠT** · **trên `HEAD`: TRƯỢT 18 phép** — đúng «5 danh sách model cũ thiếu gpt-oss-120b» của FU-496 (`#aiModelSelect` · `#filterAIModel` · `#uvModel` · `#uvHistoryModel` · `#filterModel`) |

Hai bộ thử ở thư mục scratchpad của phiên, **chưa commit** (lệnh giao việc: không tạo tệp nào khác ngoài tệp này) — người gọi quyết có đưa vào
`evidence/` không.

Quét ngược (§60.3) tên model đã rút trong 8 tệp được sửa, phân loại: `CHU_THICH` (các dòng FU-496 ở trên) · nhóm «Đã ngừng — chỉ xem lịch sử»
(3 ô lọc — cố ý) · `CODE` giữ nguyên: `app.js:467-474` (tô màu thẻ model kiểu AI cho dòng lịch sử, có cả gpt-oss-120b) · `accuracy.js:7-24`
(bảng màu; model đã rút nay vẽ ở nhóm Legacy bằng màu cố định) · `model-names.js:28-39` (emoji trang trí cho mọi model kể cả dòng cũ). Không có chỗ `TRONG_PROMPT` / `GHI_VAO_PROMPT` (chỉ là frontend).
Không còn chỗ nào trình bày model đã rút như model hiện hành / mặc định / «tốt nhất» ở phía frontend.

---

## 8. Không sửa ở frontend — CẦN SỬA PHÍA MÁY CHỦ (không đụng theo lệnh)

1. **Mục 2 — «Model tốt nhất» /accuracy:** chọn ở `web/backend/database.py:3682`
   (`best_model = max(per_model, key=lambda x: x['win_rate'])['model']`, hàm `get_accuracy_dashboard` `database.py:3497`, gọi từ
   `/api/accuracy/dashboard` `main.py:4582-4590`): không lọc theo đội, không sàn mẫu ⇒ claude-sonnet-4-6 n=17 (s02 P12). `accuracy.js:213-216` chỉ
   in `overall.best_model`. Gợi ý: lọc `per_model` theo `get_output_eligible_ids()` + sàn mẫu — hoặc bỏ hẳn thẻ vì QD-085.
2. **Huy hiệu «xx% 30d» còn gắn cho model đã rút:** `model_registry.py:1067` `ALL_RUNTIME_MODELS` (status ACTIVE/SHADOW_AUTO/REGISTERED, còn
   glm-5.1 · claude-sonnet-4-6 — s01) → `main.py:366` `RUNTIME_MODELS` → `/api/model-warnings` `main.py:5802-5817`. Ở /app, sau mục 4 các dòng
   model đã rút mặc định bị ẩn nên huy hiệu chỉ hiện khi bấm «Hiện tất cả». (Ngưỡng huy hiệu so nền từng miền: ngoài phạm vi.)
3. **Cảnh báo hôm nay /accuracy câm vĩnh viễn:** `main.py:5981` tập `AI_MODELS` của `/api/accuracy/today-warnings` (`main.py:5952`) thiếu
   gpt-oss-120b, còn 5 model đã rút; ngưỡng `ai_count >= 5` (`main.py:6038`, `main.py:6074`) không bao giờ đạt với 3 AI chính thức.
4. **Liên quan, ngoài 7 mục:** `main.py:2874` `get_smart_default_model()` (tập `AI_PAID` `main.py:2882`) và `/api/model-selection` (`AI_PAID`
   `main.py:5582`) vẫn chọn «model mặc định/tốt nhất» trong tập có model đã rút, thiếu gpt-oss-120b. Không trang nào trong 8 tệp gọi hai đường này.

Số dòng `main.py` đọc lúc ~10:30 ngày 02/12 — tệp đang được sửa song song nên có thể đã xê dịch.

---

## 9. Phát hiện thêm, CHƯA sửa (ngoài 7 mục / cố ý để lại)

- Chú thích ở mã phía máy chủ trỏ số dòng frontend nay đã lệch (chỉ là chú thích): `main.py:6540` và `_v11042_kiem_status_khach.py:22`
  «user-view.js:243» → nay **252** · `main.py:9320` «user-view.js:426» → **435** · `main.py:9324` «user-view.js:466-487» → **475-506** ·
  `main.py:4606` «app.js:2082» → **2067** · `_v11222_ghi_fu500.py:36` «index.html:463 combo-super ⭐⭐⭐⭐⭐» → sao đã gỡ (dòng 462).
- `index.html:925` tooltip «DĐ Ban Đầu» ghi «lúc 04:00»; lượt sớm thật chạy 05:00 (`free_predict_time`, s02 P4 `created 05:00:0x`).
  Cùng chữ «04:00» ở tooltip nhóm No-Token `accuracy.js:63`.
- `accuracy.js` nhóm HYBRID WATCH: tooltip «Kết hợp ML + AI + rules … Khi CHOT → 71% đúng» — sai sau Câu D-1 (V11222) và là con số chưa kiểm;
  theo sổ, mô tả combo-super được sửa trong gói FU-495 + FU-500 sau khi Câu D qua kiểm sống ⇒ để nguyên. Nhóm ML Components tooltip
  «chủ yếu feed ensemble. WR 51-58%» và nhãn «No-Token Cross-Check» chưa nói 4 ML · smart-ml · smart-ensemble là phiếu chính thức.
- `OFFICIAL_ROSTER_MODELS` (`app.js:2025-2029`) là danh sách viết cứng phía trình duyệt — chưa có API nào trả đội bỏ phiếu theo miền.
  Đổi đội ⇒ sửa cùng lúc với `model_registry` (cùng loại rủi ro «kiem_code cứng 15» trong sổ quyết định).
- `pnl-tracker.html:849-870` khối «Diagnostic source / lane-test preview» (ẩn mặc định) còn lựa chọn «Lane-test» (dòng 856) dù lane thử đã dừng
  (QD-086 C1 · QD-089). Không thuộc 7 mục.

`model-names.js` không sửa: không có danh sách «hiện hành» — chỉ bảng emoji trang trí + quy tắc viết hoa, dùng cho mọi model kể cả dòng cũ;
gpt-oss-120b đã có emoji. `pnl-tracker.html` không sửa: không có danh sách model; «Mỗi nháy trúng» ngoài phạm vi.
