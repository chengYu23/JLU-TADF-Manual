"""Chinese full-text search with matching bigram tokenization."""

from __future__ import annotations

import re

from sphinx.search.zh import SearchChinese


class SearchChineseBigram(SearchChinese):
    """Index CJK bigrams so partial Chinese queries can match reliably."""

    js_splitter_code = r'''
var splitQuery = function(query) {
  var terms = [];
  var cjkRuns = query.match(/[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]+/g) || [];
  cjkRuns.forEach(function(run) {
    if (run.length === 2) terms.push(run);
    else for (var i = 0; i < run.length - 1; i++) terms.push(run.slice(i, i + 2));
  });
  terms = terms.concat(query.match(/[a-zA-Z0-9_]+/g) || []);
  return Array.from(new Set(terms));
}
'''

    def split(self, input: str) -> list[str]:
        terms = super().split(input)
        for run in re.findall(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]+", input):
            if len(run) == 2:
                terms.append(run)
            else:
                terms.extend(run[index : index + 2] for index in range(len(run) - 1))
        return terms


def setup(app):
    app.add_search_language(SearchChineseBigram)
    return {"version": "1.0", "parallel_read_safe": True}
