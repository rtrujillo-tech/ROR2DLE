        let itemsData = [];
        let secretItem = null;
        let guessCount = 0;
        let previousGuesses = [];
        let currentMatches = []; // Current search suggestions (top one is used on Enter)

        const CELL_STAGGER_MS = 150; // Delay between each column fading in

        // DLC acronyms -> full names (keys are lowercase for case-insensitive lookup)
        const DLC_NAMES = {
            'hc': 'Hallowed Concepts',
            'ac': 'Alloyed Collective',
            'sotv': 'Survivors of the Void',
            'sots': 'Seekers of the Storm'
        };

        const searchInput = document.getElementById('searchInput');
        const resultsContainer = document.getElementById('results');
        const guessGrid = document.getElementById('guessGrid');
        const banner = document.getElementById('game-banner');

        // Turns a DLC acronym (e.g. "SotV") into its full name.
        // Empty values show as "Base Game"; unknown values are shown unchanged.
        function formatDlc(dlc) {
            if (!dlc) return 'Base Game';
            const raw = String(dlc).trim();
            return DLC_NAMES[raw.toLowerCase()] || raw;
        }

        function getTierBgClass(tier) {
            if (!tier) return '';
            const t = tier.toLowerCase();
            if (t.includes('void')) return 'bg-void';
            if (t.includes('uncommon')) return 'bg-uncommon';
            if (t.includes('common')) return 'bg-common';
            if (t.includes('legendary')) return 'bg-legendary';
            if (t.includes('lunar')) return 'bg-lunar';
            if (t.includes('boss')) return 'bg-boss';
            if (t.includes('elite')) return 'bg-elite';
            if (t.includes('equipment')) return 'bg-equipment';
            if (t.includes('meal')) return 'bg-meal';
            if (t.includes('page')) return 'bg-page';
            if (t.includes('hallowed')) return 'bg-hallowed';
            return '';
        }

        // Fetch Data & Setup Daily Seed
        fetch('/../../data/content/items.json')
            .then(res => res.json())
            .then(data => {
                itemsData = data;

                // 🚨 TESTING MODE 🚨

                // OPTION 1: Pick a random item that has categories
                //const testableItems = itemsData.filter(item => item.category && item.category !== 'None' && item.category !== '');

                // Safety net: if no items have categories, fall back to the whole list so it doesn't crash
                //const pool = testableItems.length > 0 ? testableItems : itemsData;
                //secretItem = pool[Math.floor(Math.random() * pool.length)];

                // OPTION 2: Hardcode a specific item (Uncomment the line below to use this instead)
                //secretItem = itemsData.find(i => i.name === "Defense Nucleus");

                // ---------------------------------------------------------
                // (The daily seed logic is disabled for testing)
                const today = new Date();
                const dateString = `${today.getFullYear()}${today.getMonth() + 1}${today.getDate()}`;
                const seed = parseInt(dateString);
                secretItem = itemsData[seed % itemsData.length];
                // ---------------------------------------------------------

                console.log("Secret Item:", secretItem.name, "| Category:", secretItem.category);
            })
            .catch(err => console.error("Could not load items.json", err));

        // Modals
        document.getElementById('btn-how-to').addEventListener('click', () => {
            document.getElementById('modal-how-to').classList.remove('hidden');
        });
        document.getElementById('btn-stats').addEventListener('click', () => {
            document.getElementById('modal-stats').classList.remove('hidden');
        });
        document.querySelectorAll('.close-modal').forEach(btn => {
            btn.addEventListener('click', (e) => e.target.closest('.fixed').classList.add('hidden'));
        });

        // Search Logic
        searchInput.addEventListener('input', (e) => {
            const query = e.target.value.toLowerCase();
            resultsContainer.innerHTML = '';
            currentMatches = [];

            if (query.length === 0) {
                resultsContainer.classList.add('hidden');
                return;
            }

        const matches = itemsData
            .filter(item => !previousGuesses.includes(item.name))
            .filter(item => item.name.toLowerCase().includes(query))
            .slice(0, 5);
            currentMatches = matches;

            if (matches.length > 0) {
                resultsContainer.classList.remove('hidden');
                matches.forEach(item => {
                    const div = document.createElement('div');
                    div.className = "px-4 py-3 cursor-pointer hover:bg-[#05d9e8]/20 border-b border-gray-700 text-white flex items-center gap-4 transition-colors";
                    div.innerHTML = `<img src="${item.image_url}" class="w-8 h-8 object-contain" onerror="this.style.display='none'"><span class="font-semibold text-sm">${item.name}</span>`;
                    div.onclick = () => submitGuess(item);
                    resultsContainer.appendChild(div);
                });
            } else {
                resultsContainer.classList.add('hidden');
            }
        });

        // Enter key submits the top search result
        searchInput.addEventListener('keydown', (e) => {
            if (e.key === 'Enter') {
                e.preventDefault();
                if (currentMatches.length > 0) {
                    submitGuess(currentMatches[0]);
                }
            }
        });

        document.addEventListener('click', (e) => {
            if (!searchInput.contains(e.target) && !resultsContainer.contains(e.target)) {
                resultsContainer.classList.add('hidden');
            }
        });

        function showBanner(text, isWin) {
            banner.innerText = text;
            banner.className = `fixed top-0 left-0 w-full z-[200] text-center py-4 font-bold text-xl uppercase tracking-widest shadow-lg text-white ${isWin ? 'bg-[#2ecc71]' : 'bg-red-600'}`;
            void banner.offsetWidth;
            banner.classList.add('show');
            setTimeout(() => { banner.classList.remove('show'); }, 4000);
        }

        // 🚨 HARDENED QWEN FUNCTION 🚨
        function checkPartialMatch(guessedItem, secretItem, fieldName) {
            // Protect against null/undefined values
            const guessVal = String(guessedItem[fieldName] || '').toLowerCase();
            const secretVal = String(secretItem[fieldName] || '').toLowerCase();

            if (fieldName === 'category') {
                const guessedCats = guessVal.split(',').map(s => s.trim());
                const secretCats = secretVal.split(',').map(s => s.trim());
                return guessedCats.some(cat => secretCats.includes(cat));
            }

            if (fieldName === 'tier') {
                const getBase = (t) => {
                    if (t.includes('common')) return 'common';
                    if (t.includes('uncommon')) return 'uncommon';
                    if (t.includes('legendary')) return 'legendary';
                    return t;
                };
                return getBase(guessVal) === getBase(secretVal);
            }

            if (fieldName === 'color') {
                if (fieldName === 'color') {
                    const guessColors  = normalizeColors(guessedItem.color);
                    const secretColors = normalizeColors(secretItem.color);
                    return guessColors.some(c => secretColors.includes(c));
                }
            }

            return false;
        }

        // One shared normalizer: lowercase, collapse spaces/punctuation inside each token
        function normalizeColors(value) {
            return String(value || '')
            .split('/')
            .map(s => s.toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim())
            .filter(Boolean);
        }

        // --- UNIFIED CELL CREATOR ---
        function createCell(content, matchStatus, extraClass = '', isImageCell = false) {
            const cell = document.createElement('div');

            if (matchStatus === 'exact') {
                cell.className = 'grid-cell';
                cell.style.setProperty('--cell-bg', 'var(--color-correct)');
                cell.style.setProperty('--cell-border', 'var(--border-correct)');
            } else if (matchStatus === 'partial') {
                cell.className = 'grid-cell bg-partial';
            } else {
                cell.className = `grid-cell ${extraClass}`;
            }

            if (isImageCell && content.image_url) {
                const img = document.createElement('img');
                img.src = content.image_url;
                img.onerror = () => img.style.display = 'none';
                cell.appendChild(img);
                const span = document.createElement('span');
                span.innerText = content.name;
                cell.appendChild(span);
            } else {
                cell.innerText = content || 'None';
            }
            return cell;
        }

        // --- HINT LOGIC ---
        const hintConfig = {
            'hint-unlock': {
                threshold: 3,
                panel: 'hint-panel-unlock',
                textEl: 'hint-text-unlock',
                getText: () => `${secretItem.unlock}`
            },
            'hint-rarity': {
                threshold: 8,
                panel: 'hint-panel-rarity',
                textEl: 'hint-text-rarity',
                getText: () => `${secretItem.tier}`
            },
            'hint-desc': {
                threshold: 15,
                panel: 'hint-panel-desc',
                textEl: 'hint-text-desc',
                getText: () => `"${secretItem.description}"`
            }
        };

        const revealedHints = new Set();

        function updateHintButtons() {
            for (const [btnId, cfg] of Object.entries(hintConfig)) {
                const remaining = Math.max(0, cfg.threshold - guessCount);
                const btn = document.getElementById(btnId);
                const counter = btn.querySelector('.hint-counter');

                counter.innerText = `(${remaining} ${remaining === 1 ? 'guess' : 'guesses'} left)`;
                btn.disabled = remaining > 0;
         }
        }

        // Once revealed, a hint stays visible permanently
        for (const [btnId, cfg] of Object.entries(hintConfig)) {
            document.getElementById(btnId).addEventListener('click', () => {
                if (revealedHints.has(btnId)) return;
                revealedHints.add(btnId);

                document.getElementById(cfg.textEl).innerText = cfg.getText();
                document.getElementById(cfg.panel).classList.remove('hidden');
                document.getElementById('hint-display').classList.remove('hidden');
            });
        }
        updateHintButtons();
        // ------------------

        function submitGuess(guessedItem) {
            console.log('GUESS color:', JSON.stringify(guessedItem.color), '| SECRET color:', JSON.stringify(secretItem.color));
            if (!secretItem) return; // Data not loaded yet
            if (guessCount >= 1000) return;

            if (previousGuesses.includes(guessedItem.name)) {
                alert("You already guessed that!");
                return;
            }

            searchInput.value = '';
            resultsContainer.innerHTML = '';
            resultsContainer.classList.add('hidden');
            currentMatches = [];
            document.getElementById('empty-state')?.remove();

            guessCount++;
            updateHintButtons();
            previousGuesses.push(guessedItem.name);

            const row = document.createElement('div');
            row.className = "w-full grid grid-cols-6 gap-2";
            const isMatch = guessedItem.name === secretItem.name;

            // 1. Item Image & Name
            const nameMatch = isMatch ? 'exact' : 'none';
            row.appendChild(createCell(guessedItem, nameMatch, getTierBgClass(guessedItem.tier), true));

            // 2. Tier (with Arrows)
            let tierText = guessedItem.tier || 'Unknown';
            const guessTierLower = String(guessedItem.tier).toLowerCase();
            const secretTierLower = String(secretItem.tier).toLowerCase();

            const getBaseWeight = (t) => {
                if (t.includes('uncommon')) return 2;
                if (t.includes('common')) return 1;
                if (t.includes('legendary')) return 3;
                if (t.includes('boss')) return 3; // 🚨 Boss is now equal to Legendary
                return 0; // Lunar, Equipment, etc., get 0 and will NOT show arrows
            };

            const guessWeight = getBaseWeight(guessTierLower);
            const secretWeight = getBaseWeight(secretTierLower);

            if (guessTierLower !== secretTierLower && guessWeight > 0 && secretWeight > 0) {
                if (guessWeight < secretWeight) tierText += ' ▲';
                if (guessWeight > secretWeight) tierText += ' ▼';
            }

            const tierMatch = (guessedItem.tier === secretItem.tier) ? 'exact' :
                              (checkPartialMatch(guessedItem, secretItem, 'tier') ? 'partial' : 'none');
            row.appendChild(createCell(tierText, tierMatch));

             // 3. Color
            const guessColors  = normalizeColors(guessedItem.color);
            const secretColors = normalizeColors(secretItem.color);

            const colorMatch =
            (guessColors.length > 0 && guessColors.join('/') === secretColors.join('/')) ? 'exact' :
            (guessColors.some(c => secretColors.includes(c)) ? 'partial' : 'none');

            const colorDisplay = guessedItem.color ? String(guessedItem.color).trim().toUpperCase() : 'Unknown';
            row.appendChild(createCell(colorDisplay, colorMatch));
	    
	     // 4. Category
            const catMatch = (guessedItem.category === secretItem.category) ? 'exact' :
                             (checkPartialMatch(guessedItem, secretItem, 'category') ? 'partial' : 'none');
            row.appendChild(createCell(guessedItem.category || 'None', catMatch));

            // 5. Stacking
            const stackMatch = (guessedItem.stack === secretItem.stack) ? 'exact' : 'none';
            row.appendChild(createCell(guessedItem.stack || 'None', stackMatch));

            // 6. DLC (acronym expanded to full name)
            const dlcMatch = (guessedItem.dlc === secretItem.dlc) ? 'exact' : 'none';
            row.appendChild(createCell(formatDlc(guessedItem.dlc), dlcMatch));

            // Stagger the fade-in of each column, left to right
            Array.from(row.children).forEach((cell, i) => {
                cell.style.animationDelay = `${i * CELL_STAGGER_MS}ms`;
            });

            guessGrid.prepend(row);

            if (isMatch) {
                // Wait until the last column has finished fading in
                const revealTime = (row.children.length - 1) * CELL_STAGGER_MS + 500;
                setTimeout(() => showBanner("Target Identified!", true), revealTime + 200);
            }
        }
