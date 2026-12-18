# API reference generated from repository OpenAPI

OpenAPI SHA-256: 898e600de0729d7c548581e228be821e8c36a4e167ef5925d46cf268b0149720

```json
{
  "components": {
    "schemas": {
      "AnalysisClientPolicy": {
        "properties": {
          "automaticRefund": {
            "const": true,
            "title": "Automaticrefund",
            "type": "boolean"
          },
          "balanceReserved": {
            "const": false,
            "title": "Balancereserved",
            "type": "boolean"
          },
          "chargeStage": {
            "const": "beforeAnalysis",
            "title": "Chargestage",
            "type": "string"
          },
          "creditsPerStartedMinute": {
            "title": "Creditsperstartedminute",
            "type": "integer"
          },
          "maxDurationMs": {
            "title": "Maxdurationms",
            "type": "integer"
          }
        },
        "required": [
          "maxDurationMs",
          "creditsPerStartedMinute",
          "balanceReserved",
          "chargeStage",
          "automaticRefund"
        ],
        "title": "AnalysisClientPolicy",
        "type": "object"
      },
      "ClientCapabilitiesResponse": {
        "properties": {
          "creditsBalance": {
            "title": "Creditsbalance",
            "type": "integer"
          },
          "limits": {
            "additionalProperties": true,
            "title": "Limits",
            "type": "object"
          },
          "policy": {
            "$ref": "#/components/schemas/AnalysisClientPolicy"
          },
          "preprocessingCreditsPerStartedMinute": {
            "anyOf": [
              {
                "type": "integer"
              },
              {
                "type": "null"
              }
            ],
            "title": "Preprocessingcreditsperstartedminute"
          }
        },
        "required": [
          "creditsBalance",
          "limits",
          "policy"
        ],
        "title": "ClientCapabilitiesResponse",
        "type": "object"
      },
      "CreateUploadRequest": {
        "properties": {
          "contentType": {
            "maxLength": 128,
            "minLength": 1,
            "title": "Contenttype",
            "type": "string"
          },
          "fileName": {
            "maxLength": 512,
            "minLength": 1,
            "title": "Filename",
            "type": "string"
          },
          "sizeBytes": {
            "exclusiveMinimum": 0.0,
            "title": "Sizebytes",
            "type": "integer"
          }
        },
        "required": [
          "fileName",
          "contentType",
          "sizeBytes"
        ],
        "title": "CreateUploadRequest",
        "type": "object"
      },
      "DraftAsset": {
        "properties": {
          "downloadUrl": {
            "title": "Downloadurl",
            "type": "string"
          },
          "name": {
            "title": "Name",
            "type": "string"
          },
          "sizeBytes": {
            "exclusiveMinimum": 0.0,
            "title": "Sizebytes",
            "type": "integer"
          }
        },
        "required": [
          "name",
          "sizeBytes",
          "downloadUrl"
        ],
        "title": "DraftAsset",
        "type": "object"
      },
      "DraftSegment": {
        "properties": {
          "endMs": {
            "title": "Endms",
            "type": "integer"
          },
          "startMs": {
            "title": "Startms",
            "type": "integer"
          },
          "text": {
            "title": "Text",
            "type": "string"
          }
        },
        "required": [
          "startMs",
          "endMs",
          "text"
        ],
        "title": "DraftSegment",
        "type": "object"
      },
      "DraftVideoFacts": {
        "properties": {
          "fps": {
            "anyOf": [
              {
                "type": "number"
              },
              {
                "type": "null"
              }
            ],
            "title": "Fps"
          },
          "height": {
            "anyOf": [
              {
                "type": "integer"
              },
              {
                "type": "null"
              }
            ],
            "title": "Height"
          },
          "platform": {
            "anyOf": [
              {
                "type": "string"
              },
              {
                "type": "null"
              }
            ],
            "title": "Platform"
          },
          "width": {
            "anyOf": [
              {
                "type": "integer"
              },
              {
                "type": "null"
              }
            ],
            "title": "Width"
          }
        },
        "required": [
          "platform",
          "width",
          "height",
          "fps"
        ],
        "title": "DraftVideoFacts",
        "type": "object"
      },
      "DramaAdaptation": {
        "additionalProperties": false,
        "properties": {
          "outline": {
            "items": {
              "maxLength": 600,
              "minLength": 1,
              "type": "string"
            },
            "maxItems": 8,
            "minItems": 3,
            "title": "Outline",
            "type": "array"
          },
          "premise": {
            "maxLength": 600,
            "minLength": 1,
            "title": "Premise",
            "type": "string"
          },
          "shots": {
            "items": {
              "maxLength": 600,
              "minLength": 1,
              "type": "string"
            },
            "maxItems": 8,
            "minItems": 3,
            "title": "Shots",
            "type": "array"
          },
          "visualPrompt": {
            "maxLength": 600,
            "minLength": 1,
            "title": "Visualprompt",
            "type": "string"
          }
        },
        "required": [
          "premise",
          "outline",
          "shots",
          "visualPrompt"
        ],
        "title": "DramaAdaptation",
        "type": "object"
      },
      "DramaBeat": {
        "additionalProperties": false,
        "properties": {
          "conflict": {
            "maxLength": 600,
            "minLength": 1,
            "title": "Conflict",
            "type": "string"
          },
          "emotion": {
            "maxLength": 600,
            "minLength": 1,
            "title": "Emotion",
            "type": "string"
          },
          "endMs": {
            "maximum": 600000.0,
            "minimum": 0.0,
            "title": "Endms",
            "type": "integer"
          },
          "evidence": {
            "maxLength": 600,
            "minLength": 1,
            "title": "Evidence",
            "type": "string"
          },
          "intensity": {
            "maximum": 5.0,
            "minimum": 1.0,
            "title": "Intensity",
            "type": "integer"
          },
          "label": {
            "maxLength": 600,
            "minLength": 1,
            "title": "Label",
            "type": "string"
          },
          "startMs": {
            "maximum": 600000.0,
            "minimum": 0.0,
            "title": "Startms",
            "type": "integer"
          },
          "technique": {
            "maxLength": 600,
            "minLength": 1,
            "title": "Technique",
            "type": "string"
          }
        },
        "required": [
          "startMs",
          "endMs",
          "label",
          "evidence",
          "conflict",
          "technique",
          "emotion",
          "intensity"
        ],
        "title": "DramaBeat",
        "type": "object"
      },
      "DramaBreakdown": {
        "additionalProperties": false,
        "properties": {
          "adaptation": {
            "$ref": "#/components/schemas/DramaAdaptation"
          },
          "beats": {
            "items": {
              "$ref": "#/components/schemas/DramaBeat"
            },
            "maxItems": 12,
            "minItems": 3,
            "title": "Beats",
            "type": "array"
          },
          "characters": {
            "items": {
              "$ref": "#/components/schemas/DramaCharacter"
            },
            "maxItems": 8,
            "title": "Characters",
            "type": "array"
          },
          "ending": {
            "$ref": "#/components/schemas/DramaEnding"
          },
          "limitations": {
            "items": {
              "maxLength": 600,
              "minLength": 1,
              "type": "string"
            },
            "maxItems": 6,
            "title": "Limitations",
            "type": "array"
          },
          "opening": {
            "$ref": "#/components/schemas/DramaOpening"
          },
          "retention": {
            "items": {
              "$ref": "#/components/schemas/DramaRetention"
            },
            "maxItems": 5,
            "minItems": 1,
            "title": "Retention",
            "type": "array"
          },
          "title": {
            "maxLength": 600,
            "minLength": 1,
            "title": "Title",
            "type": "string"
          }
        },
        "required": [
          "title",
          "opening",
          "beats",
          "characters",
          "retention",
          "ending",
          "adaptation",
          "limitations"
        ],
        "title": "DramaBreakdown",
        "type": "object"
      },
      "DramaCharacter": {
        "additionalProperties": false,
        "properties": {
          "beatIndex": {
            "maximum": 12.0,
            "minimum": 1.0,
            "title": "Beatindex",
            "type": "integer"
          },
          "goal": {
            "maxLength": 600,
            "minLength": 1,
            "title": "Goal",
            "type": "string"
          },
          "name": {
            "maxLength": 600,
            "minLength": 1,
            "title": "Name",
            "type": "string"
          },
          "relationship": {
            "maxLength": 600,
            "minLength": 1,
            "title": "Relationship",
            "type": "string"
          }
        },
        "required": [
          "name",
          "goal",
          "relationship",
          "beatIndex"
        ],
        "title": "DramaCharacter",
        "type": "object"
      },
      "DramaEnding": {
        "additionalProperties": false,
        "properties": {
          "payoff": {
            "maxLength": 600,
            "minLength": 1,
            "title": "Payoff",
            "type": "string"
          },
          "question": {
            "maxLength": 600,
            "minLength": 1,
            "title": "Question",
            "type": "string"
          }
        },
        "required": [
          "question",
          "payoff"
        ],
        "title": "DramaEnding",
        "type": "object"
      },
      "DramaOpening": {
        "additionalProperties": false,
        "properties": {
          "analysis": {
            "maxLength": 600,
            "minLength": 1,
            "title": "Analysis",
            "type": "string"
          },
          "endMs": {
            "exclusiveMinimum": 0.0,
            "maximum": 3000.0,
            "title": "Endms",
            "type": "integer"
          },
          "evidence": {
            "maxLength": 600,
            "minLength": 1,
            "title": "Evidence",
            "type": "string"
          },
          "startMs": {
            "maximum": 0.0,
            "minimum": 0.0,
            "title": "Startms",
            "type": "integer"
          }
        },
        "required": [
          "startMs",
          "endMs",
          "evidence",
          "analysis"
        ],
        "title": "DramaOpening",
        "type": "object"
      },
      "DramaRetention": {
        "additionalProperties": false,
        "properties": {
          "beatIndex": {
            "maximum": 12.0,
            "minimum": 1.0,
            "title": "Beatindex",
            "type": "integer"
          },
          "experiment": {
            "maxLength": 600,
            "minLength": 1,
            "title": "Experiment",
            "type": "string"
          },
          "reason": {
            "maxLength": 600,
            "minLength": 1,
            "title": "Reason",
            "type": "string"
          }
        },
        "required": [
          "beatIndex",
          "reason",
          "experiment"
        ],
        "title": "DramaRetention",
        "type": "object"
      },
      "HTTPValidationError": {
        "properties": {
          "detail": {
            "items": {
              "$ref": "#/components/schemas/ValidationError"
            },
            "title": "Detail",
            "type": "array"
          }
        },
        "title": "HTTPValidationError",
        "type": "object"
      },
      "JobStatus": {
        "enum": [
          "CREATED",
          "QUEUED",
          "INGESTING",
          "PREPROCESSING",
          "TRANSCRIBING",
          "ANALYZING",
          "SYNTHESIZING",
          "VALIDATING",
          "MATERIALS_READY",
          "COMPLETED",
          "PARTIAL",
          "FAILED",
          "CANCEL_REQUESTED",
          "CANCELLED",
          "EXPIRED",
          "BLOCKED"
        ],
        "title": "JobStatus",
        "type": "string"
      },
      "LinkAnalysisSubmissionRequest": {
        "additionalProperties": false,
        "properties": {
          "mode": {
            "default": "skill",
            "enum": [
              "full",
              "script",
              "marketing",
              "remake",
              "skill"
            ],
            "title": "Mode",
            "type": "string"
          },
          "options": {
            "anyOf": [
              {
                "$ref": "#/components/schemas/SubmissionOptions"
              },
              {
                "type": "null"
              }
            ]
          },
          "sourceUrl": {
            "maxLength": 4096,
            "minLength": 1,
            "title": "Sourceurl",
            "type": "string"
          }
        },
        "required": [
          "sourceUrl"
        ],
        "title": "LinkAnalysisSubmissionRequest",
        "type": "object"
      },
      "LocalDraftInstruction": {
        "properties": {
          "instruction": {
            "title": "Instruction",
            "type": "string"
          },
          "jobId": {
            "format": "uuid",
            "title": "Jobid",
            "type": "string"
          },
          "revision": {
            "title": "Revision",
            "type": "string"
          },
          "stage": {
            "enum": [
              "analysis",
              "creative"
            ],
            "title": "Stage",
            "type": "string"
          }
        },
        "required": [
          "jobId",
          "revision",
          "stage",
          "instruction"
        ],
        "title": "LocalDraftInstruction",
        "type": "object"
      },
      "LocalDraftMaterials": {
        "properties": {
          "assets": {
            "items": {
              "$ref": "#/components/schemas/DraftAsset"
            },
            "title": "Assets",
            "type": "array"
          },
          "durationMs": {
            "anyOf": [
              {
                "type": "integer"
              },
              {
                "type": "null"
              }
            ],
            "title": "Durationms"
          },
          "jobId": {
            "format": "uuid",
            "title": "Jobid",
            "type": "string"
          },
          "outputLanguage": {
            "title": "Outputlanguage",
            "type": "string"
          },
          "revision": {
            "title": "Revision",
            "type": "string"
          },
          "title": {
            "title": "Title",
            "type": "string"
          },
          "transcript": {
            "items": {
              "$ref": "#/components/schemas/DraftSegment"
            },
            "title": "Transcript",
            "type": "array"
          },
          "video": {
            "$ref": "#/components/schemas/DraftVideoFacts"
          }
        },
        "required": [
          "jobId",
          "revision",
          "title",
          "outputLanguage",
          "durationMs",
          "video",
          "transcript",
          "assets"
        ],
        "title": "LocalDraftMaterials",
        "type": "object"
      },
      "ReportContentResponse": {
        "properties": {
          "availableViews": {
            "items": {
              "type": "string"
            },
            "title": "Availableviews",
            "type": "array"
          },
          "complete": {
            "title": "Complete",
            "type": "boolean"
          },
          "content": {
            "title": "Content",
            "type": "string"
          },
          "contentVersion": {
            "title": "Contentversion",
            "type": "string"
          },
          "jobId": {
            "title": "Jobid",
            "type": "string"
          },
          "missingViews": {
            "items": {
              "type": "string"
            },
            "title": "Missingviews",
            "type": "array"
          },
          "nextCursor": {
            "anyOf": [
              {
                "type": "string"
              },
              {
                "type": "null"
              }
            ],
            "title": "Nextcursor"
          },
          "reportId": {
            "title": "Reportid",
            "type": "string"
          },
          "reportStatus": {
            "title": "Reportstatus",
            "type": "string"
          },
          "view": {
            "enum": [
              "summary",
              "analysis",
              "creative"
            ],
            "title": "View",
            "type": "string"
          }
        },
        "required": [
          "jobId",
          "reportId",
          "view",
          "contentVersion",
          "content",
          "complete",
          "nextCursor",
          "reportStatus",
          "availableViews",
          "missingViews"
        ],
        "title": "ReportContentResponse",
        "type": "object"
      },
      "SeriesBatch": {
        "additionalProperties": false,
        "properties": {
          "maxCredits": {
            "exclusiveMinimum": 0.0,
            "maximum": 1000000.0,
            "title": "Maxcredits",
            "type": "integer"
          },
          "mode": {
            "enum": [
              "drama",
              "full",
              "script",
              "marketing",
              "remake"
            ],
            "title": "Mode",
            "type": "string"
          },
          "numbers": {
            "items": {
              "maximum": 1000.0,
              "minimum": 1.0,
              "type": "integer"
            },
            "maxItems": 1000,
            "minItems": 1,
            "title": "Numbers",
            "type": "array"
          },
          "revision": {
            "minimum": 1.0,
            "title": "Revision",
            "type": "integer"
          }
        },
        "required": [
          "numbers",
          "mode",
          "maxCredits",
          "revision"
        ],
        "title": "SeriesBatch",
        "type": "object"
      },
      "SeriesCharacter": {
        "properties": {
          "episodes": {
            "items": {
              "type": "integer"
            },
            "title": "Episodes",
            "type": "array"
          },
          "name": {
            "title": "Name",
            "type": "string"
          }
        },
        "required": [
          "name",
          "episodes"
        ],
        "title": "SeriesCharacter",
        "type": "object"
      },
      "SeriesControl": {
        "additionalProperties": false,
        "properties": {
          "action": {
            "enum": [
              "pause",
              "resume",
              "cancel"
            ],
            "title": "Action",
            "type": "string"
          },
          "revision": {
            "minimum": 1.0,
            "title": "Revision",
            "type": "integer"
          }
        },
        "required": [
          "action",
          "revision"
        ],
        "title": "SeriesControl",
        "type": "object"
      },
      "SeriesCreate": {
        "additionalProperties": false,
        "properties": {
          "sourceUrl": {
            "maxLength": 4096,
            "minLength": 1,
            "title": "Sourceurl",
            "type": "string"
          }
        },
        "required": [
          "sourceUrl"
        ],
        "title": "SeriesCreate",
        "type": "object"
      },
      "SeriesEpisode": {
        "properties": {
          "billedCredits": {
            "title": "Billedcredits",
            "type": "integer"
          },
          "durationMs": {
            "anyOf": [
              {
                "type": "integer"
              },
              {
                "type": "null"
              }
            ],
            "title": "Durationms"
          },
          "errorCode": {
            "anyOf": [
              {
                "type": "string"
              },
              {
                "type": "null"
              }
            ],
            "title": "Errorcode"
          },
          "estimatedCredits": {
            "anyOf": [
              {
                "type": "integer"
              },
              {
                "type": "null"
              }
            ],
            "title": "Estimatedcredits"
          },
          "externalId": {
            "title": "Externalid",
            "type": "string"
          },
          "fileName": {
            "anyOf": [
              {
                "type": "string"
              },
              {
                "type": "null"
              }
            ],
            "title": "Filename"
          },
          "jobId": {
            "anyOf": [
              {
                "format": "uuid",
                "type": "string"
              },
              {
                "type": "null"
              }
            ],
            "title": "Jobid"
          },
          "mediaId": {
            "anyOf": [
              {
                "format": "uuid",
                "type": "string"
              },
              {
                "type": "null"
              }
            ],
            "title": "Mediaid"
          },
          "number": {
            "title": "Number",
            "type": "integer"
          },
          "progressPercent": {
            "title": "Progresspercent",
            "type": "integer"
          },
          "refundedCredits": {
            "title": "Refundedcredits",
            "type": "integer"
          },
          "status": {
            "title": "Status",
            "type": "string"
          }
        },
        "required": [
          "number",
          "externalId",
          "mediaId",
          "fileName",
          "durationMs",
          "estimatedCredits",
          "jobId",
          "status",
          "progressPercent",
          "errorCode",
          "billedCredits",
          "refundedCredits"
        ],
        "title": "SeriesEpisode",
        "type": "object"
      },
      "SeriesEpisodeInsight": {
        "properties": {
          "characters": {
            "items": {
              "$ref": "#/components/schemas/DramaCharacter"
            },
            "title": "Characters",
            "type": "array"
          },
          "endingQuestion": {
            "title": "Endingquestion",
            "type": "string"
          },
          "jobId": {
            "format": "uuid",
            "title": "Jobid",
            "type": "string"
          },
          "number": {
            "title": "Number",
            "type": "integer"
          },
          "opening": {
            "title": "Opening",
            "type": "string"
          },
          "payoff": {
            "title": "Payoff",
            "type": "string"
          },
          "peakEmotion": {
            "title": "Peakemotion",
            "type": "string"
          },
          "peakIntensity": {
            "title": "Peakintensity",
            "type": "integer"
          },
          "peakMs": {
            "title": "Peakms",
            "type": "integer"
          },
          "retention": {
            "items": {
              "type": "string"
            },
            "title": "Retention",
            "type": "array"
          },
          "summary": {
            "title": "Summary",
            "type": "string"
          }
        },
        "required": [
          "number",
          "jobId",
          "summary",
          "opening",
          "endingQuestion",
          "payoff",
          "peakEmotion",
          "peakIntensity",
          "peakMs",
          "characters",
          "retention"
        ],
        "title": "SeriesEpisodeInsight",
        "type": "object"
      },
      "SeriesInsights": {
        "properties": {
          "analyzedNumbers": {
            "items": {
              "type": "integer"
            },
            "title": "Analyzednumbers",
            "type": "array"
          },
          "characters": {
            "items": {
              "$ref": "#/components/schemas/SeriesCharacter"
            },
            "title": "Characters",
            "type": "array"
          },
          "episodeCount": {
            "title": "Episodecount",
            "type": "integer"
          },
          "episodes": {
            "items": {
              "$ref": "#/components/schemas/SeriesEpisodeInsight"
            },
            "title": "Episodes",
            "type": "array"
          },
          "nextAfter": {
            "anyOf": [
              {
                "type": "integer"
              },
              {
                "type": "null"
              }
            ],
            "title": "Nextafter"
          },
          "projectId": {
            "format": "uuid",
            "title": "Projectid",
            "type": "string"
          },
          "title": {
            "title": "Title",
            "type": "string"
          }
        },
        "required": [
          "projectId",
          "title",
          "episodeCount",
          "analyzedNumbers",
          "episodes",
          "characters",
          "nextAfter"
        ],
        "title": "SeriesInsights",
        "type": "object"
      },
      "SeriesProject": {
        "properties": {
          "balance": {
            "title": "Balance",
            "type": "integer"
          },
          "completedCount": {
            "title": "Completedcount",
            "type": "integer"
          },
          "creditsPerMinute": {
            "title": "Creditsperminute",
            "type": "integer"
          },
          "episodeCount": {
            "title": "Episodecount",
            "type": "integer"
          },
          "episodes": {
            "items": {
              "$ref": "#/components/schemas/SeriesEpisode"
            },
            "title": "Episodes",
            "type": "array"
          },
          "id": {
            "format": "uuid",
            "title": "Id",
            "type": "string"
          },
          "maxDurationMs": {
            "title": "Maxdurationms",
            "type": "integer"
          },
          "pauseReason": {
            "anyOf": [
              {
                "type": "string"
              },
              {
                "type": "null"
              }
            ],
            "title": "Pausereason"
          },
          "previewNumber": {
            "anyOf": [
              {
                "type": "integer"
              },
              {
                "type": "null"
              }
            ],
            "title": "Previewnumber"
          },
          "revision": {
            "title": "Revision",
            "type": "integer"
          },
          "seriesId": {
            "title": "Seriesid",
            "type": "string"
          },
          "status": {
            "enum": [
              "DRAFT",
              "RUNNING",
              "PAUSED",
              "CANCELLED",
              "FINISHED"
            ],
            "title": "Status",
            "type": "string"
          },
          "targetNumber": {
            "anyOf": [
              {
                "type": "integer"
              },
              {
                "type": "null"
              }
            ],
            "title": "Targetnumber"
          },
          "title": {
            "title": "Title",
            "type": "string"
          },
          "updatedAt": {
            "format": "date-time",
            "title": "Updatedat",
            "type": "string"
          }
        },
        "required": [
          "id",
          "seriesId",
          "title",
          "targetNumber",
          "previewNumber",
          "episodeCount",
          "completedCount",
          "status",
          "pauseReason",
          "revision",
          "updatedAt",
          "balance",
          "creditsPerMinute",
          "maxDurationMs",
          "episodes"
        ],
        "title": "SeriesProject",
        "type": "object"
      },
      "SeriesProjectList": {
        "properties": {
          "items": {
            "items": {
              "$ref": "#/components/schemas/SeriesSummary"
            },
            "title": "Items",
            "type": "array"
          },
          "nextCursor": {
            "anyOf": [
              {
                "format": "uuid",
                "type": "string"
              },
              {
                "type": "null"
              }
            ],
            "title": "Nextcursor"
          }
        },
        "required": [
          "items",
          "nextCursor"
        ],
        "title": "SeriesProjectList",
        "type": "object"
      },
      "SeriesSource": {
        "additionalProperties": false,
        "properties": {
          "confirmedFullEpisode": {
            "const": true,
            "title": "Confirmedfullepisode",
            "type": "boolean"
          },
          "durationMs": {
            "exclusiveMinimum": 0.0,
            "maximum": 600000.0,
            "title": "Durationms",
            "type": "integer"
          },
          "mediaId": {
            "format": "uuid",
            "title": "Mediaid",
            "type": "string"
          },
          "number": {
            "maximum": 1000.0,
            "minimum": 1.0,
            "title": "Number",
            "type": "integer"
          },
          "previousMediaId": {
            "anyOf": [
              {
                "format": "uuid",
                "type": "string"
              },
              {
                "type": "null"
              }
            ],
            "title": "Previousmediaid"
          }
        },
        "required": [
          "number",
          "mediaId",
          "previousMediaId",
          "durationMs",
          "confirmedFullEpisode"
        ],
        "title": "SeriesSource",
        "type": "object"
      },
      "SeriesSummary": {
        "properties": {
          "completedCount": {
            "title": "Completedcount",
            "type": "integer"
          },
          "episodeCount": {
            "title": "Episodecount",
            "type": "integer"
          },
          "id": {
            "format": "uuid",
            "title": "Id",
            "type": "string"
          },
          "pauseReason": {
            "anyOf": [
              {
                "type": "string"
              },
              {
                "type": "null"
              }
            ],
            "title": "Pausereason"
          },
          "previewNumber": {
            "anyOf": [
              {
                "type": "integer"
              },
              {
                "type": "null"
              }
            ],
            "title": "Previewnumber"
          },
          "revision": {
            "title": "Revision",
            "type": "integer"
          },
          "seriesId": {
            "title": "Seriesid",
            "type": "string"
          },
          "status": {
            "enum": [
              "DRAFT",
              "RUNNING",
              "PAUSED",
              "CANCELLED",
              "FINISHED"
            ],
            "title": "Status",
            "type": "string"
          },
          "targetNumber": {
            "anyOf": [
              {
                "type": "integer"
              },
              {
                "type": "null"
              }
            ],
            "title": "Targetnumber"
          },
          "title": {
            "title": "Title",
            "type": "string"
          },
          "updatedAt": {
            "format": "date-time",
            "title": "Updatedat",
            "type": "string"
          }
        },
        "required": [
          "id",
          "seriesId",
          "title",
          "targetNumber",
          "previewNumber",
          "episodeCount",
          "completedCount",
          "status",
          "pauseReason",
          "revision",
          "updatedAt"
        ],
        "title": "SeriesSummary",
        "type": "object"
      },
      "SubmissionOptions": {
        "additionalProperties": false,
        "properties": {
          "detectSubtitles": {
            "default": true,
            "title": "Detectsubtitles",
            "type": "boolean"
          },
          "generateRemakePrompts": {
            "default": false,
            "title": "Generateremakeprompts",
            "type": "boolean"
          },
          "localPreprocessingRate": {
            "anyOf": [
              {
                "maximum": 429496729.0,
                "minimum": 1.0,
                "type": "integer"
              },
              {
                "type": "null"
              }
            ],
            "title": "Localpreprocessingrate"
          },
          "outputLanguage": {
            "default": "zh-CN",
            "enum": [
              "zh-CN",
              "en-US"
            ],
            "title": "Outputlanguage",
            "type": "string"
          },
          "retainOriginal": {
            "default": true,
            "title": "Retainoriginal",
            "type": "boolean"
          },
          "retentionDays": {
            "anyOf": [
              {
                "enum": [
                  7,
                  30,
                  90
                ],
                "type": "integer"
              },
              {
                "type": "null"
              }
            ],
            "title": "Retentiondays"
          },
          "speakerDiarization": {
            "default": true,
            "title": "Speakerdiarization",
            "type": "boolean"
          }
        },
        "title": "SubmissionOptions",
        "type": "object"
      },
      "SubmissionReceipt": {
        "additionalProperties": false,
        "properties": {
          "acceptedAt": {
            "format": "date-time",
            "title": "Acceptedat",
            "type": "string"
          },
          "jobId": {
            "format": "uuid",
            "title": "Jobid",
            "type": "string"
          },
          "mediaId": {
            "format": "uuid",
            "title": "Mediaid",
            "type": "string"
          }
        },
        "required": [
          "jobId",
          "mediaId",
          "acceptedAt"
        ],
        "title": "SubmissionReceipt",
        "type": "object"
      },
      "ValidationError": {
        "properties": {
          "ctx": {
            "title": "Context",
            "type": "object"
          },
          "input": {
            "title": "Input"
          },
          "loc": {
            "items": {
              "anyOf": [
                {
                  "type": "string"
                },
                {
                  "type": "integer"
                }
              ]
            },
            "title": "Location",
            "type": "array"
          },
          "msg": {
            "title": "Message",
            "type": "string"
          },
          "type": {
            "title": "Error Type",
            "type": "string"
          }
        },
        "required": [
          "loc",
          "msg",
          "type"
        ],
        "title": "ValidationError",
        "type": "object"
      }
    }
  },
  "openapi": "3.1.0",
  "paths": {
    "/api/v1/analysis-jobs": {
      "get": {
        "operationId": "list_analysis_jobs_api_v1_analysis_jobs_get",
        "parameters": [
          {
            "in": "query",
            "name": "cursor",
            "required": false,
            "schema": {
              "anyOf": [
                {
                  "format": "uuid",
                  "type": "string"
                },
                {
                  "type": "null"
                }
              ],
              "title": "Cursor"
            }
          },
          {
            "in": "query",
            "name": "limit",
            "required": false,
            "schema": {
              "default": 25,
              "maximum": 100,
              "minimum": 1,
              "title": "Limit",
              "type": "integer"
            }
          },
          {
            "in": "query",
            "name": "status",
            "required": false,
            "schema": {
              "anyOf": [
                {
                  "$ref": "#/components/schemas/JobStatus"
                },
                {
                  "type": "null"
                }
              ],
              "title": "Status"
            }
          },
          {
            "in": "query",
            "name": "platform",
            "required": false,
            "schema": {
              "anyOf": [
                {
                  "maxLength": 64,
                  "minLength": 1,
                  "type": "string"
                },
                {
                  "type": "null"
                }
              ],
              "title": "Platform"
            }
          },
          {
            "in": "query",
            "name": "mode",
            "required": false,
            "schema": {
              "anyOf": [
                {
                  "enum": [
                    "full",
                    "script",
                    "marketing",
                    "remake",
                    "skill",
                    "drama"
                  ],
                  "type": "string"
                },
                {
                  "type": "null"
                }
              ],
              "title": "Mode"
            }
          },
          {
            "in": "query",
            "name": "q",
            "required": false,
            "schema": {
              "anyOf": [
                {
                  "maxLength": 256,
                  "minLength": 1,
                  "type": "string"
                },
                {
                  "type": "null"
                }
              ],
              "title": "Q"
            }
          },
          {
            "in": "query",
            "name": "createdFrom",
            "required": false,
            "schema": {
              "anyOf": [
                {
                  "format": "date-time",
                  "type": "string"
                },
                {
                  "type": "null"
                }
              ],
              "title": "Createdfrom"
            }
          },
          {
            "in": "query",
            "name": "createdTo",
            "required": false,
            "schema": {
              "anyOf": [
                {
                  "format": "date-time",
                  "type": "string"
                },
                {
                  "type": "null"
                }
              ],
              "title": "Createdto"
            }
          },
          {
            "in": "query",
            "name": "sort",
            "required": false,
            "schema": {
              "default": "createdAt",
              "enum": [
                "createdAt",
                "updatedAt"
              ],
              "title": "Sort",
              "type": "string"
            }
          },
          {
            "in": "query",
            "name": "direction",
            "required": false,
            "schema": {
              "default": "desc",
              "enum": [
                "asc",
                "desc"
              ],
              "title": "Direction",
              "type": "string"
            }
          },
          {
            "in": "header",
            "name": "authorization",
            "required": false,
            "schema": {
              "anyOf": [
                {
                  "type": "string"
                },
                {
                  "type": "null"
                }
              ],
              "title": "Authorization"
            }
          }
        ],
        "responses": {
          "200": {
            "content": {
              "application/json": {
                "schema": {
                  "additionalProperties": true,
                  "title": "Response List Analysis Jobs Api V1 Analysis Jobs Get",
                  "type": "object"
                }
              }
            },
            "description": "Successful Response"
          },
          "422": {
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/HTTPValidationError"
                }
              }
            },
            "description": "Validation Error"
          }
        },
        "summary": "List Analysis Jobs",
        "tags": [
          "analysis"
        ]
      }
    },
    "/api/v1/analysis-jobs/{job_id}": {
      "get": {
        "operationId": "get_analysis_job_api_v1_analysis_jobs__job_id__get",
        "parameters": [
          {
            "in": "path",
            "name": "job_id",
            "required": true,
            "schema": {
              "format": "uuid",
              "title": "Job Id",
              "type": "string"
            }
          },
          {
            "in": "header",
            "name": "authorization",
            "required": false,
            "schema": {
              "anyOf": [
                {
                  "type": "string"
                },
                {
                  "type": "null"
                }
              ],
              "title": "Authorization"
            }
          }
        ],
        "responses": {
          "200": {
            "content": {
              "application/json": {
                "schema": {
                  "additionalProperties": true,
                  "title": "Response Get Analysis Job Api V1 Analysis Jobs  Job Id  Get",
                  "type": "object"
                }
              }
            },
            "description": "Successful Response"
          },
          "422": {
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/HTTPValidationError"
                }
              }
            },
            "description": "Validation Error"
          }
        },
        "summary": "Get Analysis Job",
        "tags": [
          "analysis"
        ]
      }
    },
    "/api/v1/analysis-jobs/{job_id}/local-draft/instructions/{stage}": {
      "get": {
        "operationId": "draft_instruction_api_v1_analysis_jobs__job_id__local_draft_instructions__stage__get",
        "parameters": [
          {
            "in": "path",
            "name": "stage",
            "required": true,
            "schema": {
              "enum": [
                "analysis",
                "creative"
              ],
              "title": "Stage",
              "type": "string"
            }
          },
          {
            "in": "path",
            "name": "job_id",
            "required": true,
            "schema": {
              "format": "uuid",
              "title": "Job Id",
              "type": "string"
            }
          },
          {
            "in": "query",
            "name": "revision",
            "required": true,
            "schema": {
              "pattern": "^[a-f0-9]{64}$",
              "title": "Revision",
              "type": "string"
            }
          },
          {
            "in": "header",
            "name": "authorization",
            "required": false,
            "schema": {
              "anyOf": [
                {
                  "type": "string"
                },
                {
                  "type": "null"
                }
              ],
              "title": "Authorization"
            }
          }
        ],
        "responses": {
          "200": {
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/LocalDraftInstruction"
                }
              }
            },
            "description": "Successful Response"
          },
          "422": {
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/HTTPValidationError"
                }
              }
            },
            "description": "Validation Error"
          }
        },
        "summary": "Draft Instruction",
        "tags": [
          "analysis"
        ]
      }
    },
    "/api/v1/analysis-jobs/{job_id}/local-draft/materials": {
      "get": {
        "operationId": "draft_materials_api_v1_analysis_jobs__job_id__local_draft_materials_get",
        "parameters": [
          {
            "in": "path",
            "name": "job_id",
            "required": true,
            "schema": {
              "format": "uuid",
              "title": "Job Id",
              "type": "string"
            }
          },
          {
            "in": "header",
            "name": "authorization",
            "required": false,
            "schema": {
              "anyOf": [
                {
                  "type": "string"
                },
                {
                  "type": "null"
                }
              ],
              "title": "Authorization"
            }
          }
        ],
        "responses": {
          "200": {
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/LocalDraftMaterials"
                }
              }
            },
            "description": "Successful Response"
          },
          "422": {
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/HTTPValidationError"
                }
              }
            },
            "description": "Validation Error"
          }
        },
        "summary": "Draft Materials",
        "tags": [
          "analysis"
        ]
      }
    },
    "/api/v1/analysis-submissions": {
      "post": {
        "operationId": "submit_link_analysis_api_v1_analysis_submissions_post",
        "parameters": [
          {
            "in": "header",
            "name": "Idempotency-Key",
            "required": true,
            "schema": {
              "maxLength": 128,
              "minLength": 1,
              "title": "Idempotency-Key",
              "type": "string"
            }
          },
          {
            "in": "header",
            "name": "authorization",
            "required": false,
            "schema": {
              "anyOf": [
                {
                  "type": "string"
                },
                {
                  "type": "null"
                }
              ],
              "title": "Authorization"
            }
          },
          {
            "description": "Optional non-negative decimal balance precondition (0..2147483647). An accepted receipt replays first. New acceptance compares under the credits lock; a mismatch returns 412 CREDITS_BALANCE_CHANGED. Equal duplicate values are allowed.",
            "in": "header",
            "name": "If-Credits-Balance",
            "required": false,
            "schema": {
              "anyOf": [
                {
                  "maximum": 2147483647,
                  "minimum": 0,
                  "type": "integer"
                },
                {
                  "type": "null"
                }
              ],
              "description": "Optional non-negative decimal balance precondition (0..2147483647). An accepted receipt replays first. New acceptance compares under the credits lock; a mismatch returns 412 CREDITS_BALANCE_CHANGED. Equal duplicate values are allowed.",
              "title": "If-Credits-Balance"
            }
          }
        ],
        "requestBody": {
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/LinkAnalysisSubmissionRequest"
              }
            }
          },
          "required": true
        },
        "responses": {
          "202": {
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/SubmissionReceipt"
                }
              }
            },
            "description": "Successful Response"
          },
          "409": {
            "description": "Submission conflict, insufficient credits, or preprocessing disabled."
          },
          "412": {
            "description": "CREDITS_BALANCE_CHANGED or PREPROCESSING_RATE_CHANGED. No new job accepted."
          },
          "422": {
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/HTTPValidationError"
                }
              }
            },
            "description": "Validation Error"
          }
        },
        "summary": "Submit Link Analysis",
        "tags": [
          "analysis"
        ]
      }
    },
    "/api/v1/media/uploads": {
      "post": {
        "operationId": "create_upload_api_v1_media_uploads_post",
        "parameters": [
          {
            "in": "header",
            "name": "Idempotency-Key",
            "required": true,
            "schema": {
              "maxLength": 128,
              "minLength": 1,
              "title": "Idempotency-Key",
              "type": "string"
            }
          },
          {
            "in": "header",
            "name": "authorization",
            "required": false,
            "schema": {
              "anyOf": [
                {
                  "type": "string"
                },
                {
                  "type": "null"
                }
              ],
              "title": "Authorization"
            }
          }
        ],
        "requestBody": {
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/CreateUploadRequest"
              }
            }
          },
          "required": true
        },
        "responses": {
          "201": {
            "content": {
              "application/json": {
                "schema": {
                  "additionalProperties": true,
                  "title": "Response Create Upload Api V1 Media Uploads Post",
                  "type": "object"
                }
              }
            },
            "description": "Successful Response"
          },
          "422": {
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/HTTPValidationError"
                }
              }
            },
            "description": "Validation Error"
          }
        },
        "summary": "Create Upload",
        "tags": [
          "media"
        ]
      }
    },
    "/api/v1/media/{media_id}/upload-confirmations": {
      "post": {
        "operationId": "confirm_upload_api_v1_media__media_id__upload_confirmations_post",
        "parameters": [
          {
            "in": "path",
            "name": "media_id",
            "required": true,
            "schema": {
              "format": "uuid",
              "title": "Media Id",
              "type": "string"
            }
          },
          {
            "in": "header",
            "name": "Idempotency-Key",
            "required": true,
            "schema": {
              "maxLength": 128,
              "minLength": 1,
              "title": "Idempotency-Key",
              "type": "string"
            }
          },
          {
            "in": "header",
            "name": "authorization",
            "required": false,
            "schema": {
              "anyOf": [
                {
                  "type": "string"
                },
                {
                  "type": "null"
                }
              ],
              "title": "Authorization"
            }
          }
        ],
        "responses": {
          "200": {
            "content": {
              "application/json": {
                "schema": {
                  "additionalProperties": {
                    "type": "string"
                  },
                  "title": "Response Confirm Upload Api V1 Media  Media Id  Upload Confirmations Post",
                  "type": "object"
                }
              }
            },
            "description": "Successful Response"
          },
          "422": {
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/HTTPValidationError"
                }
              }
            },
            "description": "Validation Error"
          }
        },
        "summary": "Confirm Upload",
        "tags": [
          "media"
        ]
      }
    },
    "/api/v1/reports/{job_id}/content": {
      "get": {
        "operationId": "get_report_content_api_v1_reports__job_id__content_get",
        "parameters": [
          {
            "in": "path",
            "name": "job_id",
            "required": true,
            "schema": {
              "format": "uuid",
              "title": "Job Id",
              "type": "string"
            }
          },
          {
            "in": "query",
            "name": "view",
            "required": false,
            "schema": {
              "default": "summary",
              "enum": [
                "summary",
                "analysis",
                "creative"
              ],
              "title": "View",
              "type": "string"
            }
          },
          {
            "in": "query",
            "name": "cursor",
            "required": false,
            "schema": {
              "anyOf": [
                {
                  "maxLength": 2048,
                  "type": "string"
                },
                {
                  "type": "null"
                }
              ],
              "title": "Cursor"
            }
          },
          {
            "in": "header",
            "name": "authorization",
            "required": false,
            "schema": {
              "anyOf": [
                {
                  "type": "string"
                },
                {
                  "type": "null"
                }
              ],
              "title": "Authorization"
            }
          }
        ],
        "responses": {
          "200": {
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ReportContentResponse"
                }
              }
            },
            "description": "Successful Response"
          },
          "422": {
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/HTTPValidationError"
                }
              }
            },
            "description": "Validation Error"
          }
        },
        "summary": "Get Report Content",
        "tags": [
          "reports"
        ]
      }
    },
    "/api/v1/reports/{job_id}/drama": {
      "get": {
        "operationId": "get_episode_drama_api_v1_reports__job_id__drama_get",
        "parameters": [
          {
            "in": "path",
            "name": "job_id",
            "required": true,
            "schema": {
              "format": "uuid",
              "title": "Job Id",
              "type": "string"
            }
          },
          {
            "in": "header",
            "name": "authorization",
            "required": false,
            "schema": {
              "anyOf": [
                {
                  "type": "string"
                },
                {
                  "type": "null"
                }
              ],
              "title": "Authorization"
            }
          }
        ],
        "responses": {
          "200": {
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/DramaBreakdown"
                }
              }
            },
            "description": "Successful Response"
          },
          "422": {
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/HTTPValidationError"
                }
              }
            },
            "description": "Validation Error"
          }
        },
        "summary": "Get Episode Drama",
        "tags": [
          "reports"
        ]
      }
    },
    "/api/v1/series-projects": {
      "get": {
        "operationId": "list_series_projects_api_v1_series_projects_get",
        "parameters": [
          {
            "in": "query",
            "name": "cursor",
            "required": false,
            "schema": {
              "anyOf": [
                {
                  "format": "uuid",
                  "type": "string"
                },
                {
                  "type": "null"
                }
              ],
              "title": "Cursor"
            }
          },
          {
            "in": "query",
            "name": "limit",
            "required": false,
            "schema": {
              "default": 25,
              "maximum": 100,
              "minimum": 1,
              "title": "Limit",
              "type": "integer"
            }
          },
          {
            "in": "header",
            "name": "authorization",
            "required": false,
            "schema": {
              "anyOf": [
                {
                  "type": "string"
                },
                {
                  "type": "null"
                }
              ],
              "title": "Authorization"
            }
          }
        ],
        "responses": {
          "200": {
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/SeriesProjectList"
                }
              }
            },
            "description": "Successful Response"
          },
          "422": {
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/HTTPValidationError"
                }
              }
            },
            "description": "Validation Error"
          }
        },
        "summary": "List Series Projects",
        "tags": [
          "series"
        ]
      },
      "post": {
        "operationId": "open_series_project_api_v1_series_projects_post",
        "parameters": [
          {
            "in": "header",
            "name": "Idempotency-Key",
            "required": true,
            "schema": {
              "maxLength": 128,
              "minLength": 1,
              "title": "Idempotency-Key",
              "type": "string"
            }
          },
          {
            "in": "header",
            "name": "authorization",
            "required": false,
            "schema": {
              "anyOf": [
                {
                  "type": "string"
                },
                {
                  "type": "null"
                }
              ],
              "title": "Authorization"
            }
          }
        ],
        "requestBody": {
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/SeriesCreate"
              }
            }
          },
          "required": true
        },
        "responses": {
          "200": {
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/SeriesProject"
                }
              }
            },
            "description": "Successful Response"
          },
          "422": {
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/HTTPValidationError"
                }
              }
            },
            "description": "Validation Error"
          }
        },
        "summary": "Open Series Project",
        "tags": [
          "series"
        ]
      }
    },
    "/api/v1/series-projects/{project_id}": {
      "get": {
        "operationId": "get_series_project_api_v1_series_projects__project_id__get",
        "parameters": [
          {
            "in": "path",
            "name": "project_id",
            "required": true,
            "schema": {
              "format": "uuid",
              "title": "Project Id",
              "type": "string"
            }
          },
          {
            "in": "header",
            "name": "authorization",
            "required": false,
            "schema": {
              "anyOf": [
                {
                  "type": "string"
                },
                {
                  "type": "null"
                }
              ],
              "title": "Authorization"
            }
          }
        ],
        "responses": {
          "200": {
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/SeriesProject"
                }
              }
            },
            "description": "Successful Response"
          },
          "422": {
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/HTTPValidationError"
                }
              }
            },
            "description": "Validation Error"
          }
        },
        "summary": "Get Series Project",
        "tags": [
          "series"
        ]
      }
    },
    "/api/v1/series-projects/{project_id}/batches": {
      "post": {
        "operationId": "start_series_batch_api_v1_series_projects__project_id__batches_post",
        "parameters": [
          {
            "in": "path",
            "name": "project_id",
            "required": true,
            "schema": {
              "format": "uuid",
              "title": "Project Id",
              "type": "string"
            }
          },
          {
            "in": "header",
            "name": "Idempotency-Key",
            "required": true,
            "schema": {
              "maxLength": 128,
              "minLength": 1,
              "title": "Idempotency-Key",
              "type": "string"
            }
          },
          {
            "in": "header",
            "name": "authorization",
            "required": false,
            "schema": {
              "anyOf": [
                {
                  "type": "string"
                },
                {
                  "type": "null"
                }
              ],
              "title": "Authorization"
            }
          }
        ],
        "requestBody": {
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/SeriesBatch"
              }
            }
          },
          "required": true
        },
        "responses": {
          "200": {
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/SeriesProject"
                }
              }
            },
            "description": "Successful Response"
          },
          "422": {
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/HTTPValidationError"
                }
              }
            },
            "description": "Validation Error"
          }
        },
        "summary": "Start Series Batch",
        "tags": [
          "series"
        ]
      }
    },
    "/api/v1/series-projects/{project_id}/controls": {
      "post": {
        "operationId": "control_series_batch_api_v1_series_projects__project_id__controls_post",
        "parameters": [
          {
            "in": "path",
            "name": "project_id",
            "required": true,
            "schema": {
              "format": "uuid",
              "title": "Project Id",
              "type": "string"
            }
          },
          {
            "in": "header",
            "name": "Idempotency-Key",
            "required": true,
            "schema": {
              "maxLength": 128,
              "minLength": 1,
              "title": "Idempotency-Key",
              "type": "string"
            }
          },
          {
            "in": "header",
            "name": "authorization",
            "required": false,
            "schema": {
              "anyOf": [
                {
                  "type": "string"
                },
                {
                  "type": "null"
                }
              ],
              "title": "Authorization"
            }
          }
        ],
        "requestBody": {
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/SeriesControl"
              }
            }
          },
          "required": true
        },
        "responses": {
          "200": {
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/SeriesProject"
                }
              }
            },
            "description": "Successful Response"
          },
          "422": {
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/HTTPValidationError"
                }
              }
            },
            "description": "Validation Error"
          }
        },
        "summary": "Control Series Batch",
        "tags": [
          "series"
        ]
      }
    },
    "/api/v1/series-projects/{project_id}/insights": {
      "get": {
        "operationId": "get_series_insights_api_v1_series_projects__project_id__insights_get",
        "parameters": [
          {
            "in": "path",
            "name": "project_id",
            "required": true,
            "schema": {
              "format": "uuid",
              "title": "Project Id",
              "type": "string"
            }
          },
          {
            "in": "query",
            "name": "after",
            "required": false,
            "schema": {
              "default": 0,
              "maximum": 1000,
              "minimum": 0,
              "title": "After",
              "type": "integer"
            }
          },
          {
            "in": "header",
            "name": "authorization",
            "required": false,
            "schema": {
              "anyOf": [
                {
                  "type": "string"
                },
                {
                  "type": "null"
                }
              ],
              "title": "Authorization"
            }
          }
        ],
        "responses": {
          "200": {
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/SeriesInsights"
                }
              }
            },
            "description": "Successful Response"
          },
          "422": {
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/HTTPValidationError"
                }
              }
            },
            "description": "Validation Error"
          }
        },
        "summary": "Get Series Insights",
        "tags": [
          "series"
        ]
      }
    },
    "/api/v1/series-projects/{project_id}/sources": {
      "post": {
        "operationId": "attach_series_source_api_v1_series_projects__project_id__sources_post",
        "parameters": [
          {
            "in": "path",
            "name": "project_id",
            "required": true,
            "schema": {
              "format": "uuid",
              "title": "Project Id",
              "type": "string"
            }
          },
          {
            "in": "header",
            "name": "Idempotency-Key",
            "required": true,
            "schema": {
              "maxLength": 128,
              "minLength": 1,
              "title": "Idempotency-Key",
              "type": "string"
            }
          },
          {
            "in": "header",
            "name": "authorization",
            "required": false,
            "schema": {
              "anyOf": [
                {
                  "type": "string"
                },
                {
                  "type": "null"
                }
              ],
              "title": "Authorization"
            }
          }
        ],
        "requestBody": {
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/SeriesSource"
              }
            }
          },
          "required": true
        },
        "responses": {
          "200": {
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/SeriesProject"
                }
              }
            },
            "description": "Successful Response"
          },
          "422": {
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/HTTPValidationError"
                }
              }
            },
            "description": "Validation Error"
          }
        },
        "summary": "Attach Series Source",
        "tags": [
          "series"
        ]
      }
    },
    "/api/v1/usage/client-capabilities": {
      "get": {
        "operationId": "get_client_capabilities_api_v1_usage_client_capabilities_get",
        "parameters": [
          {
            "in": "header",
            "name": "authorization",
            "required": false,
            "schema": {
              "anyOf": [
                {
                  "type": "string"
                },
                {
                  "type": "null"
                }
              ],
              "title": "Authorization"
            }
          }
        ],
        "responses": {
          "200": {
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/ClientCapabilitiesResponse"
                }
              }
            },
            "description": "Successful Response"
          },
          "422": {
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/HTTPValidationError"
                }
              }
            },
            "description": "Validation Error"
          }
        },
        "summary": "Get Client Capabilities",
        "tags": [
          "usage"
        ]
      }
    }
  }
}
```
