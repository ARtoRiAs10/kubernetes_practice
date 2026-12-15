{{- define "web.selectorLabels" -}}
app: web
release: {{ .Release.Name }}
{{- end }}
{{- define "web.labels" -}}
app: web
release: {{ .Release.Name }}
helm.sh/chart: {{ .Chart.Name }}
{{- end }}
