---
title: "{{ replace .File.ContentBaseName "-" " " | title }}"
date: {{ .Date }}
draft: true
tags: []
summary: ""
translationKey: ""
---

Úvodná veta, ktorú má Martin prepísať.

{{< todo >}}Doplňte text. Kým je `draft: true`, článok sa do verejného buildu nedostane.{{< /todo >}}
