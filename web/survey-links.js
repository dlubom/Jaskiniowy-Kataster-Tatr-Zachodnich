// CaveView 2.9. Odcinki L mogą stanowić jedyną drogę do innych pomiarów.
// Używamy wierzchołków modelu. Nie zmieniamy nazw stacji, flag ani statystyk.
function surveyLinkMask(ordinary, repeats) {
    const graph = new Map();
    function add(from, to, index) {
        if (!graph.has(from)) graph.set(from, []);
        graph.get(from).push({to, index});
    }
    function connect(vertices, repeated) {
        for (let i = 0; i < vertices.length; i += 2) {
            const index = repeated ? i / 2 : -1;
            add(vertices[i], vertices[i + 1], index);
            add(vertices[i + 1], vertices[i], index);
        }
    }
    connect(ordinary, false);
    connect(repeats, true);

    // Próbujemy kolejno ukryć każdy odcinek L. Uwzględniamy wcześniejsze
    // decyzje, żeby przy dwóch alternatywnych dojściach nie ukryć obu.
    const hidden = new Float32Array(repeats.length / 2);
    // Czy po tej stronie jest zwykły odcinek, bez obejścia do drugiego końca?
    function reachesSurvey(start, stop) {
        const seen = new Set([start]);
        let measured = false;
        for (const point of seen) {
            if (point === stop) return false;
            for (const {to, index} of graph.get(point)) {
                if (index === -1) measured = true;
                else if (hidden[index]) continue;
                seen.add(to);
            }
            if (measured && stop === undefined) return true;
        }
        return measured;
    }
    for (let i = 0; i < hidden.length; i++) {
        const a = repeats[2 * i], b = repeats[2 * i + 1];
        hidden[i] = 1;
        if (reachesSurvey(a, b) && reachesSurvey(b)) hidden[i] = 0;
    }
    return hidden;
}

function keepSurveyLinks(viewer) {
    let survey, repeats, mask;

    function update() {
        if (!repeats) return;
        const showAll = viewer.duplicateLegs;
        const attribute = repeats.geometry.getAttribute('instanceHideVertex');
        if (showAll) attribute.array.fill(0);
        else attribute.array.set(mask);
        attribute.needsUpdate = true;

        // Przy ukrytych powtórzeniach dowiązania należą do widocznej osi.
        // Tylko tryby niezależne od statystyk danej warstwy można przenieść.
        repeats.layers.set(showAll ? CV2.LEG_DUPLICATE : CV2.LEG_CAVE);
        const shared = [CV2.SHADING_SURVEY, CV2.SHADING_HEIGHT, CV2.SHADING_SINGLE];
        const mode = !showAll && shared.includes(viewer.shadingMode)
            ? viewer.shadingMode : CV2.SHADING_DUPLICATE;
        survey.setLegShading(CV2.LEG_DUPLICATE, mode, false);
    }

    viewer.addEventListener('newSurvey', event => {
        survey = event.survey;
        repeats = survey.getFeature(CV2.LEG_DUPLICATE);
        if (!repeats) return;
        const ordinary = survey.getFeature(CV2.LEG_CAVE);
        mask = surveyLinkMask(ordinary?.legVertices ?? [], repeats.legVertices);
        repeats.geometry.setHide(mask.slice());
    });
    viewer.addEventListener('clear', () => { survey = repeats = mask = null; });
    viewer.addEventListener('change', event => {
        if (['duplicateLegs', 'duplicateShading', 'shadingMode', 'section'].includes(event.name)) update();
    });
    viewer.ctx.cfg.addEventListener('colors', () => {
        update();
        viewer.renderView();
    });
}
