# Every surface

Each registry entry with its API route, CLI command, MCP tool, SDK method and docs anchor.

| Entry | API | CLI | MCP | SDK | Docs |
|---|---|---|---|---|---|
| `workspace.get` | `GET /v1/workspace` | `widar workspace get` | `workspace_get` | `workspace.get` in all eight | `/docs/workspace#read-the-workspace` |
| `workspace.transfer_ownership` | `POST /v1/workspace/transfer_ownership` | `widar workspace transfer-ownership` | `workspace_transfer_ownership` | members only: by path | `/docs/workspace#transfer-ownership` |
| `workspace.schedule_deletion` | `DELETE /v1/workspace` | `widar workspace delete` | `workspace_schedule_deletion` | members only: by path | `/docs/workspace#delete-the-workspace` |
| `workspace.cancel_deletion` | `POST /v1/workspace/cancel_deletion` | `widar workspace cancel-deletion` | `workspace_cancel_deletion` | members only: by path | `/docs/workspace#cancel-the-deletion` |
| `workspaces.list` | `GET /v1/workspaces` | `widar workspaces list` | `workspaces_list` | members only: by path | `/docs/workspace#list-your-workspaces` |
| `workspaces.create` | `POST /v1/workspaces` | `widar workspaces create` | `workspaces_create` | members only: by path | `/docs/workspace#create-a-workspace` |
| `workspaces.copy_members` | `POST /v1/workspaces/{to_workspace_id}/members/copy` | `widar workspaces copy-members` | `workspaces_copy_members` | members only: by path | `/docs/workspace#bring-this-workspace-s-members-to-another` |
| `workspaces.leave` | `DELETE /v1/me/workspaces/{workspace_id}` | `widar me leave` | `workspaces_leave` | members only: by path | `/docs/workspace#leave-a-workspace` |
| `workspace_members.list` | `GET /v1/members` | `widar workspace-members list` | `workspace_members_list` | `workspace_members.list` in all eight | `/docs/members#list-the-members` |
| `workspace_members.update_role` | `PATCH /v1/members/{member_id}` | `widar workspace-members set-role` | `workspace_members_update_role` | members only: by path | `/docs/members#change-a-member-s-role` |
| `workspace_members.remove` | `DELETE /v1/members/{member_id}` | `widar workspace-members remove` | `workspace_members_remove` | members only: by path | `/docs/members#remove-a-member` |
| `workspace_members.add_agent` | `POST /v1/members/agents` | `widar workspace-members add-agent` | `workspace_members_add_agent` | members only: by path | `/docs/members#add-an-ai-agent` |
| `workspace_members.pause` | `POST /v1/members/{member_id}/pause` | `widar workspace-members pause` | `workspace_members_pause` | members only: by path | `/docs/members#pause-an-ai-agent` |
| `workspace_members.resume` | `POST /v1/members/{member_id}/resume` | `widar workspace-members resume` | `workspace_members_resume` | members only: by path | `/docs/members#resume-an-ai-agent` |
| `workspace_members.rotate_token` | `POST /v1/members/{member_id}/rotate_token` | `widar workspace-members rotate-token` | `workspace_members_rotate_token` | members only: by path | `/docs/members#rotate-an-ai-agent-s-token` |
| `workspace_members.connect_link` | `POST /v1/members/{member_id}/connect_link` | `widar workspace-members connect-link` | `workspace_members_connect_link` | members only: by path | `/docs/members#make-a-connect-link` |
| `member_sign_ins.list` | `GET /v1/members/sign_ins` | `widar workspace-members sign-ins` | `member_sign_ins_list` | `member_sign_ins.list` in all eight | `/docs/members#list-how-members-sign-in` |
| `invites.list` | `GET /v1/invites` | `widar invites list` | `invites_list` | `invites.list` in all eight | `/docs/members#list-the-pending-invitations` |
| `invites.create` | `POST /v1/invites` | `widar invites create` | `invites_create` | members only: by path | `/docs/members#send-an-invitation` |
| `invites.resend` | `POST /v1/invites/{invite_id}/resend` | `widar invites resend` | `invites_resend` | members only: by path | `/docs/members#resend-an-invitation` |
| `invites.cancel` | `DELETE /v1/invites/{invite_id}` | `widar invites cancel` | `invites_cancel` | members only: by path | `/docs/members#cancel-an-invitation` |
| `me.get` | `GET /v1/me` | `widar me get` | `me_get` | members only: by path | `/docs/account#see-your-account` |
| `me.update` | `PATCH /v1/me` | `widar me update` | `me_update` | members only: by path | `/docs/account#change-your-name` |
| `me.delete` | `DELETE /v1/me` | `widar me delete` | `me_delete` | members only: by path | `/docs/account#delete-your-account` |
| `me_sign_ins.list` | `GET /v1/me/sign_ins` | `widar me sign-ins` | `me_sign_ins_list` | members only: by path | `/docs/account#list-your-recent-sign-ins` |
| `sessions.list` | `GET /v1/me/sessions` | `widar me sessions` | `sessions_list` | members only: by path | `/docs/account#list-where-you-are-signed-in` |
| `sessions.revoke` | `DELETE /v1/me/sessions/{session_id}` | `widar me sign-out` | `sessions_revoke` | members only: by path | `/docs/account#sign-out-a-session` |
| `audit_log.list` | `GET /v1/audit_log` | `widar audit list` | `audit_log_list` | members only: by path | `/docs/account#read-the-activity-log` |
| `keys.list` | `GET /v1/keys` | `widar keys list` | `keys_list` | `keys.list` in all eight | `/docs/keys#list-api-keys` |
| `keys.create` | `POST /v1/keys` | `widar keys create` | `keys_create` | `keys.create` in all eight | `/docs/keys#create-an-api-key` |
| `keys.roll` | `POST /v1/keys/{key_id}/roll` | `widar keys roll` | `keys_roll` | `keys.roll` in all eight | `/docs/keys#roll-an-api-key` |
| `keys.update` | `PATCH /v1/keys/{key_id}` | `widar keys update` | `keys_update` | `keys.update` in all eight | `/docs/keys#change-an-api-key` |
| `keys.revoke` | `DELETE /v1/keys/{key_id}` | `widar keys revoke` | `keys_revoke` | `keys.revoke` in all eight | `/docs/keys#revoke-an-api-key` |
| `keys.usage` | `GET /v1/key_usage` | `widar keys usage` | `keys_usage` | members only: by path | `/docs/keys#read-how-the-keys-are-used` |
| `key_check.get` | `GET /v1/key_check` | `widar keys check` | `key_check_get` | `key_check.get` in all eight | `/docs/keys#check-a-key` |
| `signups.create` | `POST /v1/signups` | `widar signup` | `sign_up` | `signups.create` in all eight | `/docs/sign-up#sign-up` |
| `signups.verify` | `POST /v1/signups/{signup_id}/verify` | `widar signup verify` | `signups_verify` | `signups.verify` in all eight | `/docs/sign-up#verify-a-sign-up` |
| `billing.get` | `GET /v1/billing` | `widar billing get` | `billing_get` | `billing.get` in all eight | `/docs/billing#read-billing-and-plan` |
| `plans.list` | `GET /v1/plans` | `widar plans list` | `plans_list` | `plans.list` in all eight | `/docs/billing#list-the-plans-and-prices` |
| `usage.get` | `GET /v1/usage` | `widar usage get` | `usage_get` | `usage.get` in all eight | `/docs/billing#read-usage` |
| `plan.preview` | `GET /v1/billing/plan/preview` | `widar plan preview` | `plan_preview` | `plan.preview` in all eight | `/docs/billing#preview-a-plan-change` |
| `plan.change` | `POST /v1/billing/plan` | `widar plan change` | `plan_change` | `plan.change` in all eight | `/docs/billing#change-the-plan` |
| `plan.cancel` | `DELETE /v1/billing/plan` | `widar plan cancel` | `plan_cancel` | members only: by path | `/docs/billing#cancel-the-plan` |
| `plan.resume` | `POST /v1/billing/plan/resume` | `widar plan resume` | `plan_resume` | members only: by path | `/docs/billing#resume-the-plan` |
| `credit.add` | `POST /v1/billing/top_ups` | `widar credit add` | `credit_add` | members only: by path | `/docs/billing#add-credit` |
| `credit.buy` | `POST /v1/credit` | `widar credit buy` | `credit_buy` | `credit.buy` in all eight | `/docs/billing#buy-credit` |
| `receipts.list` | `GET /v1/receipts` | `widar receipts list` | `receipts_list` | `receipts.list` in all eight | `/docs/billing#list-receipts` |
| `receipts.get` | `GET /v1/receipts/{receipt_id}` | `widar receipts get` | `receipts_get` | `receipts.get` in all eight | `/docs/billing#get-a-receipt` |
| `receipts.download` | `GET /v1/receipts/{receipt_id}/file` | `widar receipts download` | `receipts_download` | `receipts.download` in all eight | `/docs/billing#download-a-receipt` |
| `billing_activity.list` | `GET /v1/billing/activity` | `widar billing activity` | `billing_activity_list` | `billing_activity.list` in all eight | `/docs/billing#list-changes-to-billing` |
| `card.replace` | `POST /v1/billing/card` | `widar billing card replace` | `card_replace` | members only: by path | `/docs/billing#replace-the-card` |
| `card.remove` | `DELETE /v1/billing/card` | `widar billing card remove` | `card_remove` | members only: by path | `/docs/billing#remove-the-card` |
| `auto_reload.update` | `PATCH /v1/billing/auto_reload` | `widar billing auto-reload` | `auto_reload_update` | members only: by path | `/docs/billing#change-auto-reload` |
| `low_balance_email.update` | `PATCH /v1/billing/low_balance_email` | `widar billing low-balance-email` | `low_balance_email_update` | members only: by path | `/docs/billing#set-the-low-balance-email` |
| `billing_company.update` | `PATCH /v1/billing/company` | `widar billing company` | `billing_company_update` | members only: by path | `/docs/billing#change-the-company-on-receipts` |
| `checkout_sessions.create` | `POST /v1/checkout_sessions` | `widar checkout create` | `checkout_sessions_create` | `checkout_sessions.create` in all eight | `/docs/agent-payments#start-a-checkout` |
| `agent_payments.create` | `POST /v1/agent_payments` | `widar payments create` | `agent_payments_create` | `agent_payments.create` in all eight | `/docs/agent-payments#pay-with-a-shared-payment-token` |
| `agent_payments.list` | `GET /v1/agent_payments` | `widar payments list` | `agent_payments_list` | `agent_payments.list` in all eight | `/docs/agent-payments#list-agent-payments` |
| `agent_payments.get` | `GET /v1/agent_payments/{agent_payment_id}` | `widar payments get` | `agent_payments_get` | `agent_payments.get` in all eight | `/docs/agent-payments#get-an-agent-payment` |
| `webhooks.list` | `GET /v1/webhook_endpoints` | `widar webhooks list` | `webhooks_list` | `webhooks.list` in all eight | `/docs/webhooks#list-webhook-endpoints` |
| `webhooks.health` | `GET /v1/webhook_endpoints/health` | `widar webhooks health` | `webhooks_health` | `webhooks.health` in all eight | `/docs/webhooks#read-webhook-health` |
| `webhooks.get` | `GET /v1/webhook_endpoints/{endpoint_id}` | `widar webhooks get` | `webhooks_get` | `webhooks.get` in all eight | `/docs/webhooks#get-a-webhook-endpoint` |
| `webhooks.public_key` | `GET /v1/webhooks/public_key` | `widar webhooks public-key` | `webhooks_public_key` | `webhooks.public_key` in all eight | `/docs/webhooks#read-the-webhook-public-key` |
| `webhooks.create` | `POST /v1/webhook_endpoints` | `widar webhooks create` | `webhooks_create` | `webhooks.create` in all eight | `/docs/webhooks#create-a-webhook-endpoint` |
| `webhooks.update` | `PATCH /v1/webhook_endpoints/{endpoint_id}` | `widar webhooks update` | `webhooks_update` | `webhooks.update` in all eight | `/docs/webhooks#change-a-webhook-endpoint` |
| `webhooks.delete` | `DELETE /v1/webhook_endpoints/{endpoint_id}` | `widar webhooks delete` | `webhooks_delete` | `webhooks.delete` in all eight | `/docs/webhooks#delete-a-webhook-endpoint` |
| `webhooks.roll_secret` | `POST /v1/webhook_endpoints/{endpoint_id}/roll_secret` | `widar webhooks roll-secret` | `webhooks_roll_secret` | `webhooks.roll_secret` in all eight | `/docs/webhooks#roll-a-webhook-secret` |
| `webhooks.test` | `POST /v1/webhook_endpoints/{endpoint_id}/test` | `widar webhooks test` | `webhooks_test` | `webhooks.test` in all eight | `/docs/webhooks#send-a-test-event` |
| `webhooks.recover` | `POST /v1/webhook_endpoints/{endpoint_id}/recover` | `widar webhooks recover` | `webhooks_recover` | `webhooks.recover` in all eight | `/docs/webhooks#resend-missed-deliveries` |
| `webhook_deliveries.list` | `GET /v1/webhook_deliveries` | `widar webhooks deliveries` | `webhook_deliveries_list` | `webhook_deliveries.list` in all eight | `/docs/webhooks#list-webhook-deliveries` |
| `webhook_deliveries.get` | `GET /v1/webhook_deliveries/{delivery_id}` | `widar webhooks delivery` | `webhook_deliveries_get` | `webhook_deliveries.get` in all eight | `/docs/webhooks#get-a-webhook-delivery` |
| `webhook_deliveries.resend` | `POST /v1/webhook_deliveries/{delivery_id}/resend` | `widar webhooks resend` | `webhook_deliveries_resend` | `webhook_deliveries.resend` in all eight | `/docs/webhooks#resend-a-delivery` |
| `event_types.list` | `GET /v1/event_types` | `widar events types` | `event_types_list` | `event_types.list` in all eight | `/docs/webhooks#list-event-types` |
| `webhook_inbox.get` | `GET /v1/webhook_inbox` | `widar webhooks inbox` | `webhook_inbox_get` | `webhook_inbox.get` in all eight | `/docs/webhooks#read-the-webhook-inbox` |
| `webhook_inbox.clear` | `DELETE /v1/webhook_inbox/requests` | `widar webhooks inbox-clear` | `webhook_inbox_clear` | `webhook_inbox.clear` in all eight | `/docs/webhooks#clear-the-webhook-inbox` |
| `test_triggers.create` | `POST /v1/test_triggers` | `widar webhooks trigger` | `test_triggers_create` | `test_triggers.create` in all eight | `/docs/webhooks#trigger-a-sample-event` |
| `events.list` | `GET /v1/events` | `widar events list` | `events_list` | `events.list` in all eight | `/docs/events#list-events` |
| `events.get` | `GET /v1/events/{event_id}` | `widar events get` | `events_get` | `events.get` in all eight | `/docs/events#read-an-event` |
| `events.stream` | `GET /v1/realtime` | `widar events tail` | `events_stream` | `events.stream` in all eight | `/docs/events#follow-the-live-events` |
| `realtime.create_token` | `POST /v1/realtime/tokens` | `widar realtime token` | `realtime_create_token` | `realtime.create_token` in all eight | `/docs/events#mint-a-realtime-token` |
| `api_logs.list` | `GET /v1/request_logs` | `widar logs list` | `api_logs_list` | `api_logs.list` in all eight | `/docs/api-logs#list-api-requests` |
| `api_logs.get` | `GET /v1/request_logs/{request_id}` | `widar logs get` | `api_logs_get` | `api_logs.get` in all eight | `/docs/api-logs#read-an-api-request` |
| `agent_prompts.list` | `GET /v1/agent_prompts` | `widar prompts list` | `agent_prompts_list` | `agent_prompts.list` in all eight | `/docs/agents#list-the-agent-prompts` |
| `agent_prompts.get` | `GET /v1/agent_prompts/{name}` | `widar prompts get` | `agent_prompts_get` | `agent_prompts.get` in all eight | `/docs/agents#read-an-agent-prompt` |
| `uploads.create` | `POST /v1/uploads` | `widar uploads create` | `uploads_create` | `uploads.create` in all eight | `/docs/uploads#upload-files` |
| `uploads.get` | `GET /v1/uploads/{upload_id}` | `widar uploads get` | `uploads_get` | `uploads.get` in all eight | `/docs/uploads#read-an-upload` |
| `settings_general.get` | `GET /v1/settings/general` | `widar settings general get` | `settings_general_get` | `settings_general.get` in all eight | `/docs/settings#read-the-general-settings` |
| `settings_general.update` | `PATCH /v1/settings/general` | `widar settings general update` | `settings_general_update` | members only: by path | `/docs/settings#change-the-general-settings` |
| `workspace_logo.upload` | `PUT /v1/settings/general/logo` | `widar settings logo upload` | `workspace_logo_upload` | members only: by path | `/docs/settings#upload-the-workspace-logo` |
| `workspace_logo.remove` | `DELETE /v1/settings/general/logo` | `widar settings logo remove` | `workspace_logo_remove` | members only: by path | `/docs/settings#remove-the-workspace-logo` |
| `settings_security.get` | `GET /v1/settings/security` | `widar settings security get` | `settings_security_get` | `settings_security.get` in all eight | `/docs/settings#read-the-sign-in-settings` |
| `settings_security.update` | `PATCH /v1/settings/security` | `widar settings security update` | `settings_security_update` | `settings_security.update` in all eight | `/docs/settings#change-the-sign-in-settings` |
| `settings_security.test` | `POST /v1/settings/security/test` | `widar settings security test` | `settings_security_test` | `settings_security.test` in all eight | `/docs/settings#test-single-sign-on` |
| `sso_sign_ins.list` | `GET /v1/settings/security/sign_ins` | `widar settings security sign-ins` | `sso_sign_ins_list` | `sso_sign_ins.list` in all eight | `/docs/settings#list-single-sign-on-attempts` |
| `sso.start` | `POST /v1/sso/start` | `widar sso start` | `sso_start` | `sso.start` in all eight | `/docs/settings#sign-in-with-single-sign-on` |
| `sso.discover` | `GET /v1/sso/discover` | `widar sso discover` | `sso_discover` | `sso.discover` in all eight | `/docs/settings#find-how-an-email-signs-in` |
| `settings_notifications.get` | `GET /v1/settings/notifications` | `widar settings notifications get` | `settings_notifications_get` | `settings_notifications.get` in all eight | `/docs/settings#read-the-notice-defaults` |
| `settings_notifications.update` | `PATCH /v1/settings/notifications` | `widar settings notifications update` | `settings_notifications_update` | `settings_notifications.update` in all eight | `/docs/settings#change-a-notice-default` |
| `settings_data.get` | `GET /v1/settings/data` | `widar settings data get` | `settings_data_get` | `settings_data.get` in all eight | `/docs/settings#read-the-data-settings` |
| `settings_data.update` | `PATCH /v1/settings/data` | `widar settings data update` | `settings_data_update` | members only: by path | `/docs/settings#change-retention` |
| `settings_marking.get` | `GET /v1/settings/marking` | `widar settings marking get` | `settings_marking_get` | `settings_marking.get` in all eight | `/docs/settings#read-the-marking-defaults` |
| `settings_marking.update` | `PATCH /v1/settings/marking` | `widar settings marking update` | `settings_marking_update` | `settings_marking.update` in all eight | `/docs/settings#change-the-marking-defaults` |
| `settings_classify.get` | `GET /v1/settings/classify` | `widar settings classify get` | `settings_classify_get` | `settings_classify.get` in all eight | `/docs/settings#read-the-classifier-defaults` |
| `settings_classify.update` | `PATCH /v1/settings/classify` | `widar settings classify update` | `settings_classify_update` | `settings_classify.update` in all eight | `/docs/settings#change-the-classifier-defaults` |
| `settings_certificates.get` | `GET /v1/settings/certificates` | `widar settings certificates get` | `settings_certificates_get` | `settings_certificates.get` in all eight | `/docs/settings#read-the-certificate-settings` |
| `settings_certificates.update` | `PATCH /v1/settings/certificates` | `widar settings certificates update` | `settings_certificates_update` | `settings_certificates.update` in all eight | `/docs/settings#change-the-certificate-settings` |
| `settings_verify_pages.get` | `GET /v1/settings/verify_pages` | `widar settings verify-pages get` | `settings_verify_pages_get` | `settings_verify_pages.get` in all eight | `/docs/settings#read-the-verify-page-defaults` |
| `settings_verify_pages.update` | `PATCH /v1/settings/verify_pages` | `widar settings verify-pages update` | `settings_verify_pages_update` | `settings_verify_pages.update` in all eight | `/docs/settings#change-the-verify-page-defaults` |
| `settings_disclose.get` | `GET /v1/settings/disclose` | `widar settings disclose get` | `settings_disclose_get` | `settings_disclose.get` in all eight | `/docs/settings#read-the-disclosure-defaults` |
| `settings_disclose.update` | `PATCH /v1/settings/disclose` | `widar settings disclose update` | `settings_disclose_update` | `settings_disclose.update` in all eight | `/docs/settings#change-the-disclosure-defaults` |
| `settings_documents.get` | `GET /v1/settings/documents` | `widar settings documents get` | `settings_documents_get` | `settings_documents.get` in all eight | `/docs/settings#read-the-document-signing-settings` |
| `settings_documents.update` | `PATCH /v1/settings/documents` | `widar settings documents update` | `settings_documents_update` | `settings_documents.update` in all eight | `/docs/settings#change-the-document-signing-settings` |
| `settings_uses.get` | `GET /v1/settings/uses` | `widar settings uses get` | `settings_uses_get` | `settings_uses.get` in all eight | `/docs/settings#read-the-workspace-s-uses` |
| `settings_uses.update` | `PATCH /v1/settings/uses` | `widar settings uses update` | `settings_uses_update` | `settings_uses.update` in all eight | `/docs/settings#change-the-workspace-s-uses` |
| `overview.get` | `GET /v1/overview` | `widar overview get` | `overview_get` | `overview.get` in all eight | `/docs/overview#read-the-overview` |
| `marking_stats.get` | `GET /v1/marking/stats` | `widar marking-stats get` | `marking_stats_get` | `marking_stats.get` in all eight | `/docs/overview#read-marking-statistics` |
| `legal_entity.get` | `GET /v1/legal_entity` | `widar legal-entity get` | `legal_entity_get` | `legal_entity.get` in all eight | `/docs/legal-entity#read-the-legal-entity` |
| `legal_entity.update` | `PATCH /v1/legal_entity` | `widar legal-entity update` | `legal_entity_update` | `legal_entity.update` in all eight | `/docs/legal-entity#change-the-legal-entity` |
| `legal_entity.submit` | `POST /v1/legal_entity/submit` | `widar legal-entity submit` | `legal_entity_submit` | `legal_entity.submit` in all eight | `/docs/legal-entity#submit-the-legal-entity` |
| `legal_entity.withdraw` | `POST /v1/legal_entity/withdraw` | `widar legal-entity withdraw` | `legal_entity_withdraw` | `legal_entity.withdraw` in all eight | `/docs/legal-entity#withdraw-the-legal-entity` |
| `legal_entity_messages.reply` | `POST /v1/legal_entity/messages` | `widar legal-entity messages reply` | `legal_entity_messages_reply` | `legal_entity_messages.reply` in all eight | `/docs/legal-entity#reply-to-staff` |
| `systems.create` | `POST /v1/systems` | `widar systems create` | `systems_create` | `systems.create` in all eight | `/docs/systems#create-a-system` |
| `systems.list` | `GET /v1/systems` | `widar systems list` | `systems_list` | `systems.list` in all eight | `/docs/systems#list-systems` |
| `systems.get` | `GET /v1/systems/{system_id}` | `widar systems get` | `systems_get` | `systems.get` in all eight | `/docs/systems#get-a-system` |
| `systems.update` | `PATCH /v1/systems/{system_id}` | `widar systems update` | `systems_update` | `systems.update` in all eight | `/docs/systems#change-a-system` |
| `systems.submit_validation` | `POST /v1/systems/{system_id}/submit_validation` | `widar systems submit-validation` | `systems_submit_validation` | `systems.submit_validation` in all eight | `/docs/systems#submit-a-system-for-validation` |
| `systems.retire` | `POST /v1/systems/{system_id}/retire` | `widar systems retire` | `systems_retire` | `systems.retire` in all eight | `/docs/systems#retire-a-system` |
| `policies.list` | `GET /v1/systems/{system}/policies` | `widar policies list` | `policies_list` | `policies.list` in all eight | `/docs/systems#list-a-system-s-policies` |
| `policies.create` | `POST /v1/systems/{system}/policies` | `widar policies create` | `policies_create` | `policies.create` in all eight | `/docs/systems#draft-a-policy` |
| `policies.publish` | `POST /v1/policies/{policy_id}/publish` | `widar policies publish` | `policies_publish` | `policies.publish` in all eight | `/docs/systems#publish-a-policy` |
| `policies.compare` | `GET /v1/systems/{system}/policies/compare` | `widar policies compare` | `policies_compare` | `policies.compare` in all eight | `/docs/systems#compare-two-policy-versions` |
| `watermark_keys.list` | `GET /v1/systems/{system}/watermark_keys` | `widar watermark-keys list` | `watermark_keys_list` | `watermark_keys.list` in all eight | `/docs/watermark-keys#list-a-system-s-watermark-keys` |
| `watermark_keys.rotate` | `POST /v1/watermark_keys/{watermark_key_id}/rotate` | `widar watermark-keys rotate` | `watermark_keys_rotate` | `watermark_keys.rotate` in all eight | `/docs/watermark-keys#rotate-a-watermark-key` |
| `watermark_keys.register` | `POST /v1/watermark_keys/register` | `widar watermark-keys register` | `watermark_keys_register` | `watermark_keys.register` in all eight | `/docs/watermark-keys#register-a-key-for-detection` |
| `watermark_keys.import` | `POST /v1/watermark_keys/import` | `widar watermark-keys import` | `watermark_keys_import` | `watermark_keys.import` in all eight | `/docs/watermark-keys#import-a-key-for-attribution` |
| `watermark_keys.import_registered` | `POST /v1/watermark_keys/{watermark_key_id}/import` | within another entry's | within another entry's | `watermark_keys.import_registered` in all eight | `/docs/watermark-keys#move-a-registered-key-to-attribution` |
| `watermark_keys.send_material` | `POST /v1/watermark_keys/{watermark_key_id}/material` | within another entry's | within another entry's | `watermark_keys.send_material` in all eight | `/docs/watermark-keys#send-the-wrapped-key` |
| `watermark_keys.get` | `GET /v1/watermark_keys/{watermark_key_id}` | `widar watermark-keys get` | `watermark_keys_get` | `watermark_keys.get` in all eight | `/docs/watermark-keys#get-a-watermark-key` |
| `watermark_keys.withdraw` | `POST /v1/watermark_keys/{watermark_key_id}/withdraw` | `widar watermark-keys withdraw` | `watermark_keys_withdraw` | `watermark_keys.withdraw` in all eight | `/docs/watermark-keys#withdraw-a-key` |
| `external_schemes.list_public` | `GET /v1/public/external_schemes` | `widar external-schemes list-public` | `external_schemes_list_public` | `external_schemes.list_public` in all eight | `/docs/shared-detection#list-the-schemes-widar-reads` |
| `detection_membership.get` | `GET /v1/detection_membership` | `widar detection-membership get` | `detection_membership_get` | `detection_membership.get` in all eight | `/docs/shared-detection#read-the-detection-membership` |
| `detection_membership.update` | `PATCH /v1/detection_membership` | `widar detection-membership update` | `detection_membership_update` | `detection_membership.update` in all eight | `/docs/shared-detection#change-the-detection-membership` |
| `detection_membership.join` | `POST /v1/detection_membership/join` | `widar detection-membership join` | `detection_membership_join` | `detection_membership.join` in all eight | `/docs/shared-detection#join-shared-detection` |
| `detection_membership.leave` | `POST /v1/detection_membership/leave` | `widar detection-membership leave` | `detection_membership_leave` | `detection_membership.leave` in all eight | `/docs/shared-detection#leave-shared-detection` |
| `markings.create` | `POST /v1/markings` | `widar markings create` | `markings_create` | `markings.create` in all eight | `/docs/marking#mark-a-file` |
| `mark_records.list` | `GET /v1/mark_records` | `widar mark-records list` | `mark_records_list` | `mark_records.list` in all eight | `/docs/marking#list-mark-records` |
| `mark_records.get` | `GET /v1/mark_records/{mark_record_id}` | `widar mark-records get` | `mark_records_get` | `mark_records.get` in all eight | `/docs/marking#get-a-mark-record` |
| `marking_failures.list` | `GET /v1/marking_failures` | `widar marking-failures list` | `marking_failures_list` | `marking_failures.list` in all eight | `/docs/marking#list-marking-failures` |
| `marking_failures.resolve` | `POST /v1/marking_failures/{marking_failure_id}/resolve` | `widar marking-failures resolve` | `marking_failures_resolve` | `marking_failures.resolve` in all eight | `/docs/marking#resolve-a-marking-failure` |
| `plugin_keys.create` | `POST /v1/plugin_keys` | `widar plugin-keys create` | `plugin_keys_create` | `plugin_keys.create` in all eight | `/docs/marking#create-a-plugin-key` |
| `plugin_keys.list` | `GET /v1/plugin_keys` | `widar plugin-keys list` | `plugin_keys_list` | `plugin_keys.list` in all eight | `/docs/marking#list-plugin-keys` |
| `plugin_keys.roll` | `POST /v1/plugin_keys/{plugin_key_id}/roll` | `widar plugin-keys roll` | `plugin_keys_roll` | `plugin_keys.roll` in all eight | `/docs/marking#roll-a-plugin-key` |
| `plugin_keys.revoke` | `POST /v1/plugin_keys/{plugin_key_id}/revoke` | `widar plugin-keys revoke` | `plugin_keys_revoke` | `plugin_keys.revoke` in all eight | `/docs/marking#revoke-a-plugin-key` |
| `installs.list` | `GET /v1/installs` | `widar installs list` | `installs_list` | `installs.list` in all eight | `/docs/marking#list-installs` |
| `installs.get` | `GET /v1/installs/{install_id}` | `widar installs get` | `installs_get` | `installs.get` in all eight | `/docs/marking#get-an-install` |
| `signatures.create` | `POST /v1/signatures` | `widar signatures create` | `signatures_create` | `signatures.create` in all eight | `/docs/signing#sign-a-digest` |
| `manifests.create` | `POST /v1/manifests` | within another entry's | `manifests_create` | `manifests.create` in all eight | `/docs/signing#send-a-manifest-for-recovery` |
| `manifests.get` | `GET /v1/manifests/{manifest_id}` | `widar manifests get` | `manifests_get` | `manifests.get` in all eight | `/docs/signing#get-a-manifest` |
| `marking_batches.create` | `POST /v1/marking_batches` | `widar marking-batches create` | `marking_batches_create` | `marking_batches.create` in all eight | `/docs/documents#sign-many-pdfs` |
| `marking_batches.get` | `GET /v1/marking_batches/{marking_batch_id}` | `widar marking-batches get` | `marking_batches_get` | `marking_batches.get` in all eight | `/docs/documents#get-a-marking-batch` |
| `marking_batches.download` | `GET /v1/marking_batches/{marking_batch_id}/download` | `widar marking-batches download` | `marking_batches_download` | `marking_batches.download` in all eight | `/docs/documents#download-a-marking-batch` |
| `signing_log.list` | `GET /v1/signing_log` | `widar signing-log list` | `signing_log_list` | `signing_log.list` in all eight | `/docs/documents#read-the-signing-log` |
| `certificates.create` | `POST /v1/certificates` | `widar certificates request` | `certificates_create` | `certificates.create` in all eight | `/docs/certificates#request-a-certificate` |
| `certificates.list` | `GET /v1/certificates` | `widar certificates list` | `certificates_list` | `certificates.list` in all eight | `/docs/certificates#list-certificates` |
| `certificates.get` | `GET /v1/certificates/{certificate_id}` | `widar certificates get` | `certificates_get` | `certificates.get` in all eight | `/docs/certificates#get-a-certificate` |
| `certificates.renew` | `POST /v1/certificates/{certificate_id}/renew` | `widar certificates renew` | `certificates_renew` | `certificates.renew` in all eight | `/docs/certificates#renew-a-certificate` |
| `certificates.revoke` | `POST /v1/certificates/{certificate_id}/revoke` | `widar certificates revoke` | `certificates_revoke` | `certificates.revoke` in all eight | `/docs/certificates#revoke-a-certificate` |
| `enrolment_tokens.create` | `POST /v1/systems/{system}/enrolment_tokens` | `widar enrolment-tokens create` | `enrolment_tokens_create` | `enrolment_tokens.create` in all eight | `/docs/certificates#create-an-enrolment-token` |
| `domains.create` | `POST /v1/domains` | `widar domains create` | `domains_create` | `domains.create` in all eight | `/docs/domains#add-a-domain` |
| `domains.list` | `GET /v1/domains` | `widar domains list` | `domains_list` | `domains.list` in all eight | `/docs/domains#list-domains` |
| `domains.get` | `GET /v1/domains/{domain_id}` | `widar domains get` | `domains_get` | `domains.get` in all eight | `/docs/domains#get-a-domain` |
| `domains.delete` | `DELETE /v1/domains/{domain_id}` | `widar domains delete` | `domains_delete` | `domains.delete` in all eight | `/docs/domains#remove-a-domain` |
| `domains.validate` | `POST /v1/domains/{domain_id}/validate` | `widar domains validate` | `domains_validate` | `domains.validate` in all eight | `/docs/domains#validate-a-domain-now` |
| `certificate_log.list` | `GET /v1/public/certificate_log/entries` | `widar certificate-log list` | `certificate_log_list` | `certificate_log.list` in all eight | `/docs/certificate-log#search-the-certificate-log` |
| `certificate_log.get` | `GET /v1/public/certificate_log/entries/{index}` | `widar certificate-log get` | `certificate_log_get` | `certificate_log.get` in all eight | `/docs/certificate-log#get-a-log-entry` |
| `certificate_log.head` | `GET /v1/public/certificate_log/head` | `widar certificate-log head` | `certificate_log_head` | `certificate_log.head` in all eight | `/docs/certificate-log#read-the-signed-tree-head` |
| `certificate_log.inclusion_proof` | `GET /v1/public/certificate_log/proofs/inclusion` | `widar certificate-log proof` | `certificate_log_inclusion_proof` | `certificate_log.inclusion_proof` in all eight | `/docs/certificate-log#prove-an-entry-is-in-the-log` |
| `certificate_log.consistency_proof` | `GET /v1/public/certificate_log/proofs/consistency` | `widar certificate-log consistency` | `certificate_log_consistency_proof` | `certificate_log.consistency_proof` in all eight | `/docs/certificate-log#prove-the-log-only-grew` |
| `tsa_credentials.create` | `POST /v1/tsa_credentials` | `widar tsa-credentials create` | `tsa_credentials_create` | `tsa_credentials.create` in all eight | `/docs/timestamps#create-a-tsa-credential` |
| `tsa_credentials.list` | `GET /v1/tsa_credentials` | `widar tsa-credentials list` | `tsa_credentials_list` | `tsa_credentials.list` in all eight | `/docs/timestamps#list-tsa-credentials` |
| `tsa_credentials.revoke` | `POST /v1/tsa_credentials/{tsa_credential_id}/revoke` | `widar tsa-credentials revoke` | `tsa_credentials_revoke` | `tsa_credentials.revoke` in all eight | `/docs/timestamps#revoke-a-tsa-credential` |
| `timestamps.list` | `GET /v1/timestamps` | `widar timestamps list` | `timestamps_list` | `timestamps.list` in all eight | `/docs/timestamps#list-timestamps` |
| `timestamps.get` | `GET /v1/timestamps/{timestamp_id}` | `widar timestamps get` | `timestamps_get` | `timestamps.get` in all eight | `/docs/timestamps#get-a-timestamp` |
| `timestamps.token` | `GET /v1/timestamps/{timestamp_id}/token` | `widar timestamps token` | `timestamps_token` | `timestamps.token` in all eight | `/docs/timestamps#download-a-timestamp-token` |
| `tsa_certificates.list` | `GET /v1/tsa_certificates` | `widar tsa-certificates list` | `tsa_certificates_list` | `tsa_certificates.list` in all eight | `/docs/timestamps#list-the-tsa-certificates` |
| `verifications.create` | `POST /v1/verifications` | `widar verify` | `verifications_create` | `verifications.create` in all eight | `/docs/verify#verify-a-file` |
| `verifications.list` | `GET /v1/verifications` | `widar verifications list` | `verifications_list` | `verifications.list` in all eight | `/docs/verify#list-verifications` |
| `verifications.get` | `GET /v1/verifications/{verification_id}` | `widar verifications get` | `verifications_get` | `verifications.get` in all eight | `/docs/verify#get-a-verification` |
| `verifications.update` | `PATCH /v1/verifications/{verification_id}` | `widar verifications update` | `verifications_update` | `verifications.update` in all eight | `/docs/verify#change-a-verification-s-notes` |
| `verifications.result` | `GET /v1/verifications/{verification_id}/result` | `widar verifications result` | `verifications_result` | `verifications.result` in all eight | `/docs/verify#get-the-signed-result` |
| `verifications.share` | `POST /v1/verifications/{verification_id}/share` | `widar verifications share` | `verifications_share` | `verifications.share` in all eight | `/docs/verify#share-a-result` |
| `verify_pages.list` | `GET /v1/verify_pages` | `widar verify-pages list` | `verify_pages_list` | `verify_pages.list` in all eight | `/docs/verify-pages#list-verify-pages` |
| `verify_pages.get` | `GET /v1/verify_pages/{verify_page_id}` | `widar verify-pages get` | `verify_pages_get` | `verify_pages.get` in all eight | `/docs/verify-pages#get-a-verify-page` |
| `verify_pages.update` | `PATCH /v1/verify_pages/{verify_page_id}` | `widar verify-pages update` | `verify_pages_update` | `verify_pages.update` in all eight | `/docs/verify-pages#change-a-verify-page` |
| `verify_pages.publish` | `POST /v1/verify_pages/{verify_page_id}/publish` | `widar verify-pages publish` | `verify_pages_publish` | `verify_pages.publish` in all eight | `/docs/verify-pages#publish-a-verify-page` |
| `verify_pages.unpublish` | `POST /v1/verify_pages/{verify_page_id}/unpublish` | `widar verify-pages unpublish` | `verify_pages_unpublish` | `verify_pages.unpublish` in all eight | `/docs/verify-pages#unpublish-a-verify-page` |
| `verify_page_feedback.list` | `GET /v1/verify_pages/{verify_page_id}/feedback` | `widar verify-pages feedback list` | `verify_page_feedback_list` | `verify_page_feedback.list` in all eight | `/docs/verify-pages#list-reports-of-a-wrong-result` |
| `verify_page_feedback.review` | `POST /v1/verify_pages/{verify_page_id}/feedback/{feedback_id}/review` | `widar verify-pages feedback review` | `verify_page_feedback_review` | `verify_page_feedback.review` in all eight | `/docs/verify-pages#mark-a-report-reviewed` |
| `accreditations.apply` | `POST /v1/accreditations` | `widar accreditations apply` | `accreditations_apply` | `accreditations.apply` in all eight | `/docs/accreditations#apply-for-accreditation` |
| `accreditations.get` | `GET /v1/accreditations/{accreditation_id}` | `widar accreditations get` | `accreditations_get` | `accreditations.get` in all eight | `/docs/accreditations#get-an-accreditation` |
| `accreditations.reply` | `POST /v1/accreditations/{accreditation_id}/messages` | `widar accreditations reply` | `accreditations_reply` | `accreditations.reply` in all eight | `/docs/accreditations#answer-staff` |
| `accreditations.renew` | `POST /v1/accreditations/{accreditation_id}/renew` | `widar accreditations renew` | `accreditations_renew` | `accreditations.renew` in all eight | `/docs/accreditations#renew-an-accreditation` |
| `public_verifications.create` | `POST /v1/public/verifications` | `widar check file` | `check_file` | `public_verifications.create` in all eight | `/docs/public-verification#check-a-file` |
| `public_verifications.check_url` | `POST /v1/public/verifications` | `widar check url` | `check_url` | `public_verifications.create` in all eight with its query | `/docs/public-verification#check-a-url` |
| `public_verifications.result` | `GET /v1/public/verifications/{verification_id}/result` | `widar check result` | `get_signed_result` | `public_verifications.result` in all eight | `/docs/public-verification#get-a-signed-result` |
| `public_verifications.feedback` | `POST /v1/public/verifications/{verification_id}/feedback` | `widar check feedback` | `public_verifications_feedback` | `public_verifications.feedback` in all eight | `/docs/public-verification#report-a-wrong-result` |
| `verify_pages.check` | `POST /v1/public/verify_pages/{slug}/verifications` | `widar verify-pages check` | `check_verify_page` | `verify_pages.check` in all eight | `/docs/public-verification#check-against-a-verify-page` |
| `interop_verifications.create` | `POST /v1/public/interop/verifications` | `widar interop check` | `interop_verifications_create` | `interop_verifications.create` in all eight | `/docs/public-verification#check-through-the-interoperable-endpoint` |
| `trust_pages.get` | `GET /v1/public/trust_pages/{slug}` | `widar trust-pages get` | `trust_pages_get` | `trust_pages.get` in all eight | `/docs/public-verification#read-a-trust-page` |
| `disclosure_labels.list` | `GET /v1/public/disclosure/labels` | `widar disclosure-labels list` | `disclosure_labels_list` | `disclosure_labels.list` in all eight | `/docs/public-verification#list-the-disclosure-labels` |
| `routes.capability_record` | `GET /v1/public/routes/{workspace}` | `widar routes capability-record` | `routes_capability_record` | `routes.capability_record` in all eight | `/docs/public-verification#read-a-capability-record` |
| `recover.by_content` | `POST /c2pa/softbinding/matches/byContent` | `widar recover by-content` | `recover_by_content` | `recover.by_content` in all eight | `/docs/recover#recover-a-credential-from-a-file` |
| `recover.by_binding` | `POST /c2pa/softbinding/matches/byBinding` | `widar recover by-binding` | `recover_by_binding` | `recover.by_binding` in all eight | `/docs/recover#recover-a-credential-from-a-binding` |
| `recover.manifest` | `GET /c2pa/softbinding/manifests/{manifestId}` | `widar recover manifest` | `recover_manifest` | `recover.manifest` in all eight | `/docs/recover#get-a-recovered-manifest` |
| `recover.algorithms` | `GET /c2pa/softbinding/services/supportedAlgorithms` | `widar recover algorithms` | `recover_algorithms` | `recover.algorithms` in all eight | `/docs/recover#list-the-soft-binding-algorithms` |
| `classifications.create` | `POST /v1/classifications` | `widar classifications create` | `classifications_create` | `classifications.create` in all eight | `/docs/classify#classify-a-text` |
| `disclosure_kits.get` | `GET /v1/systems/{system}/disclosure_kit` | `widar disclosure-kits get` | `disclosure_kits_get` | `disclosure_kits.get` in all eight | `/docs/disclose#read-a-disclosure-kit` |
| `disclosure_kits.update` | `PATCH /v1/systems/{system}/disclosure_kit` | `widar disclosure-kits update` | `disclosure_kits_update` | `disclosure_kits.update` in all eight | `/docs/disclose#change-a-disclosure-kit` |
| `evidence_record.get` | `GET /v1/systems/{system}/evidence_record` | `widar evidence-record get` | `evidence_record_get` | `evidence_record.get` in all eight | `/docs/evidence#read-the-basic-evidence-record` |
| `evidence_record.download` | `GET /v1/systems/{system}/evidence_record/download` | `widar evidence-record download` | `evidence_record_download` | `evidence_record.download` in all eight | `/docs/evidence#download-the-basic-evidence-record` |
| `evidence_record.share` | `POST /v1/systems/{system}/evidence_record/share` | `widar evidence-record share` | `evidence_record_share` | `evidence_record.share` in all eight | `/docs/evidence#share-the-basic-evidence-record` |
| `evidence_packs.list_versions` | `GET /v1/systems/{system}/evidence_packs` | `widar evidence-packs list-versions` | `evidence_packs_list_versions` | `evidence_packs.list_versions` in all eight | `/docs/evidence#list-a-system-s-evidence-pack-versions` |
| `evidence_packs.generate` | `POST /v1/systems/{system}/evidence_packs/generate` | `widar evidence-packs generate` | `evidence_packs_generate` | `evidence_packs.generate` in all eight | `/docs/evidence#generate-an-evidence-pack` |
| `evidence_packs.get` | `GET /v1/evidence_packs/{evidence_pack_id}` | `widar evidence-packs get` | `evidence_packs_get` | `evidence_packs.get` in all eight | `/docs/evidence#get-an-evidence-pack` |
| `evidence_packs.download` | `GET /v1/evidence_packs/{evidence_pack_id}/download` | `widar evidence-packs download` | `evidence_packs_download` | `evidence_packs.download` in all eight | `/docs/evidence#download-an-evidence-pack` |
| `evidence_packs.share` | `POST /v1/evidence_packs/{evidence_pack_id}/share` | `widar evidence-packs share` | `evidence_packs_share` | `evidence_packs.share` in all eight | `/docs/evidence#share-an-evidence-pack` |
| `evidence_packs.compare_versions` | `GET /v1/systems/{system_id}/evidence_packs/compare` | `widar evidence-packs compare-versions` | `evidence_packs_compare_versions` | `evidence_packs.compare_versions` in all eight | `/docs/evidence#compare-two-versions` |
| `evidence_packs.compare` | `GET /v1/evidence_packs/{evidence_pack_id}/compare` | `widar evidence-packs compare` | `evidence_packs_compare` | `evidence_packs.compare` in all eight | `/docs/evidence#compare-two-evidence-packs` |
| `test_runs.create` | `POST /v1/systems/{system}/test_runs` | `widar test-runs create` | `test_runs_create` | `test_runs.create` in all eight | `/docs/evidence#start-a-test-run` |
| `test_runs.list` | `GET /v1/systems/{system}/test_runs` | `widar test-runs list` | `test_runs_list` | `test_runs.list` in all eight | `/docs/evidence#list-test-runs` |
| `test_runs.get` | `GET /v1/test_runs/{test_run_id}` | `widar test-runs get` | `test_runs_get` | `test_runs.get` in all eight | `/docs/evidence#get-a-test-run` |
| `compliance.get` | `GET /v1/compliance` | `widar compliance get` | `compliance_get` | `compliance.get` in all eight | `/docs/compliance#read-the-compliance-center` |
| `compliance_checks.list` | `GET /v1/compliance/checks` | `widar compliance-checks list` | `compliance_checks_list` | `compliance_checks.list` in all eight | `/docs/compliance#list-compliance-checks` |
| `compliance_checks.get` | `GET /v1/compliance/checks/{compliance_check_id}` | `widar compliance-checks get` | `compliance_checks_get` | `compliance_checks.get` in all eight | `/docs/compliance#get-a-compliance-check` |
| `compliance_checks.update` | `PATCH /v1/compliance/checks/{compliance_check_id}` | `widar compliance-checks update` | `compliance_checks_update` | `compliance_checks.update` in all eight | `/docs/compliance#change-a-compliance-check` |
| `compliance_checks.run` | `POST /v1/compliance/checks/{compliance_check_id}/run` | `widar compliance-checks run` | `compliance_checks_run` | `compliance_checks.run` in all eight | `/docs/compliance#run-a-compliance-check` |
| `compliance_alerts.list` | `GET /v1/compliance/alerts` | `widar compliance-alerts list` | `compliance_alerts_list` | `compliance_alerts.list` in all eight | `/docs/compliance#list-compliance-alerts` |
| `compliance_alerts.acknowledge` | `POST /v1/compliance/alerts/{compliance_alert_id}/acknowledge` | `widar compliance-alerts acknowledge` | `compliance_alerts_acknowledge` | `compliance_alerts.acknowledge` in all eight | `/docs/compliance#acknowledge-an-alert` |
| `compliance_tasks.list` | `GET /v1/compliance/tasks` | `widar compliance-tasks list` | `compliance_tasks_list` | `compliance_tasks.list` in all eight | `/docs/compliance#list-compliance-tasks` |
| `compliance_tasks.update` | `PATCH /v1/compliance/tasks/{compliance_task_id}` | `widar compliance-tasks update` | `compliance_tasks_update` | `compliance_tasks.update` in all eight | `/docs/compliance#change-a-compliance-task` |
| `compliance_tasks.close` | `POST /v1/compliance/tasks/{compliance_task_id}/close` | `widar compliance-tasks close` | `compliance_tasks_close` | `compliance_tasks.close` in all eight | `/docs/compliance#close-a-compliance-task` |
| `trust_page.get` | `GET /v1/trust_page` | `widar trust-page get` | `trust_page_get` | `trust_page.get` in all eight | `/docs/trust-page#read-the-trust-page` |
| `trust_page.update` | `PATCH /v1/trust_page` | `widar trust-page update` | `trust_page_update` | `trust_page.update` in all eight | `/docs/trust-page#change-the-trust-page` |
| `trust_page.publish` | `POST /v1/trust_page/publish` | `widar trust-page publish` | `trust_page_publish` | `trust_page.publish` in all eight | `/docs/trust-page#publish-the-trust-page` |
| `trust_page.unpublish` | `POST /v1/trust_page/unpublish` | `widar trust-page unpublish` | `trust_page_unpublish` | `trust_page.unpublish` in all eight | `/docs/trust-page#unpublish-the-trust-page` |
| `access_requests.create` | `POST /v1/access_requests` | `widar access-requests create` | `access_requests_create` | `access_requests.create` in all eight | `/docs/trust-page#ask-for-trust-page-documents` |
| `access_requests.request` | `POST /v1/public/trust_pages/{slug}/access_requests` | within another entry's | within another entry's | `access_requests.request` in all eight | `/docs/trust-page#request-trust-page-documents` |
| `access_requests.list` | `GET /v1/access_requests` | `widar access-requests list` | `access_requests_list` | `access_requests.list` in all eight | `/docs/trust-page#list-access-requests` |
| `access_requests.get` | `GET /v1/access_requests/{access_request_id}` | `widar access-requests get` | `access_requests_get` | `access_requests.get` in all eight | `/docs/trust-page#get-an-access-request` |
| `access_requests.grant` | `POST /v1/access_requests/{access_request_id}/grant` | `widar access-requests grant` | `access_requests_grant` | `access_requests.grant` in all eight | `/docs/trust-page#grant-an-access-request` |
| `access_requests.deny` | `POST /v1/access_requests/{access_request_id}/deny` | `widar access-requests deny` | `access_requests_deny` | `access_requests.deny` in all eight | `/docs/trust-page#deny-an-access-request` |
| `access_requests.revoke` | `POST /v1/access_requests/{access_request_id}/revoke` | `widar access-requests revoke` | `access_requests_revoke` | `access_requests.revoke` in all eight | `/docs/trust-page#revoke-a-grant` |
| `routes.create` | `POST /v1/routes` | `widar routes create` | `routes_create` | `routes.create` in all eight | `/docs/routes#add-a-route` |
| `routes.list` | `GET /v1/routes` | `widar routes list` | `routes_list` | `routes.list` in all eight | `/docs/routes#list-routes` |
| `routes.get` | `GET /v1/routes/{route_id}` | `widar routes get` | `routes_get` | `routes.get` in all eight | `/docs/routes#get-a-route` |
| `routes.update` | `PATCH /v1/routes/{route_id}` | `widar routes update` | `routes_update` | `routes.update` in all eight | `/docs/routes#change-a-route` |
| `routes.delete` | `DELETE /v1/routes/{route_id}` | `widar routes delete` | `routes_delete` | `routes.delete` in all eight | `/docs/routes#remove-a-route` |
| `routes.import` | `POST /v1/routes/import` | `widar routes import` | `routes_import` | `routes.import` in all eight | `/docs/routes#import-routes` |
| `routes.export` | `GET /v1/routes/export` | `widar routes export` | `routes_export` | `routes.export` in all eight | `/docs/routes#export-routes` |
| `routes.verify` | `POST /v1/routes/{route_id}/verify` | `widar routes verify` | `routes_verify` | `routes.verify` in all eight | `/docs/routes#verify-a-route` |
| `routes.eligible` | `GET /v1/routes/eligible` | `widar routes eligible` | `routes_eligible` | `routes.eligible` in all eight | `/docs/routes#find-eligible-routes` |
| `route_reports.create` | `POST /v1/routes/{route_id}/reports` | `widar routes report` | `route_reports_create` | `route_reports.create` in all eight | `/docs/routes#report-a-route-s-day` |
| `member_listing.get` | `GET /v1/member_listing` | `widar member-listing get` | `member_listing_get` | `member_listing.get` in all eight | `/docs/member-directory#read-the-member-listing` |
| `member_listing.update` | `PATCH /v1/member_listing` | `widar member-listing update` | `member_listing_update` | `member_listing.update` in all eight | `/docs/member-directory#change-the-member-listing` |
| `member_listing.submit` | `POST /v1/member_listing/submit` | `widar member-listing submit` | `member_listing_submit` | `member_listing.submit` in all eight | `/docs/member-directory#submit-the-listing` |
| `member_listing.publish` | `POST /v1/member_listing/publish` | `widar member-listing publish` | `member_listing_publish` | `member_listing.publish` in all eight | `/docs/member-directory#publish-the-listing` |
| `member_listing.unpublish` | `POST /v1/member_listing/unpublish` | `widar member-listing unpublish` | `member_listing_unpublish` | `member_listing.unpublish` in all eight | `/docs/member-directory#unpublish-the-listing` |
| `members.list` | `GET /v1/public/members` | `widar members list` | `members_list` | `members.list` in all eight | `/docs/member-directory#list-the-member-directory` |
| `members.get` | `GET /v1/public/members/{slug}` | `widar members get` | `members_get` | `members.get` in all eight | `/docs/member-directory#get-a-member-listing` |
| `badge.get` | `GET /v1/badge` | `widar badge get` | `badge_get` | `badge.get` in all eight | `/docs/badge#read-the-badge` |
| `badge.update` | `PATCH /v1/badge` | `widar badge update` | `badge_update` | `badge.update` in all eight | `/docs/badge#change-the-badge` |
| `badge.status` | `GET /v1/public/badges/{badge_id}` | `widar badge status` | `badge_status` | `badge.status` in all eight | `/docs/badge#read-a-badge-s-live-state` |
| `accreditations.list` | `GET /v1/accreditations` | `widar accreditations list` | `accreditations_list` | `accreditations.list` in all eight | `/docs/accreditation#list-accreditations` |
| `accreditations.usage` | `GET /v1/accreditations/usage` | `widar accreditations usage` | `accreditations_usage` | `accreditations.usage` in all eight | `/docs/accreditation#read-the-fact-checker-limits` |
| `addons.list` | `GET /v1/billing/addons` | `widar addons list` | `addons_list` | `addons.list` in all eight | `/docs/badge#list-the-add-ons` |
| `alert_rules.create` | `POST /v1/alert_rules` | `widar alerts create` | `alert_rules_create` | `alert_rules.create` in all eight | `/docs/settings#add-an-alert-rule` |
| `alert_rules.delete` | `DELETE /v1/alert_rules/{alert_rule_id}` | `widar alerts delete` | `alert_rules_delete` | `alert_rules.delete` in all eight | `/docs/settings#delete-an-alert-rule` |
| `alert_rules.list` | `GET /v1/alert_rules` | `widar alerts list` | `alert_rules_list` | `alert_rules.list` in all eight | `/docs/settings#list-the-alert-rules` |
| `alert_rules.preview` | `GET /v1/alert_rules/{alert_rule_id}/preview` | `widar alerts preview` | `alert_rules_preview` | `alert_rules.preview` in all eight | `/docs/settings#preview-an-alert` |
| `alert_rules.update` | `PATCH /v1/alert_rules/{alert_rule_id}` | `widar alerts update` | `alert_rules_update` | `alert_rules.update` in all eight | `/docs/settings#change-an-alert-rule` |
| `assistant_actions.confirm` | `POST /v1/assistant/actions/{action_id}/confirm` | `widar assistant-actions confirm` | `assistant_actions_confirm` | `assistant_actions.confirm` in all eight | `/docs/assistant#confirm-a-proposed-action` |
| `assistant_actions.reject` | `POST /v1/assistant/actions/{action_id}/reject` | `widar assistant-actions reject` | `assistant_actions_reject` | `assistant_actions.reject` in all eight | `/docs/assistant#reject-a-proposed-action` |
| `attestation_measurements.create` | `POST /v1/systems/{system_id}/attestation_measurements` | `widar attestation-measurements create` | `attestation_measurements_create` | `attestation_measurements.create` in all eight | `/docs/certificates#register-platform-software-for-level-2` |
| `attestation_measurements.delete` | `DELETE /v1/systems/{system_id}/attestation_measurements/{measurement_id}` | `widar attestation-measurements delete` | `attestation_measurements_delete` | `attestation_measurements.delete` in all eight | `/docs/certificates#remove-platform-software-for-level-2` |
| `attestation_measurements.list` | `GET /v1/systems/{system_id}/attestation_measurements` | `widar attestation-measurements list` | `attestation_measurements_list` | `attestation_measurements.list` in all eight | `/docs/certificates#list-platform-software-for-level-2` |
| `attestations.create` | `POST /v1/certificates/attestations` | `widar attestations create` | `attestations_create` | `attestations.create` in all eight | `/docs/certificates#send-level-2-proof-ahead` |
| `certificates.attestation_nonce` | `POST /v1/certificates/attestation_nonce` | `widar certificates attestation-nonce` | `certificates_attestation_nonce` | `certificates.attestation_nonce` in all eight | `/docs/certificates#get-an-attestation-nonce` |
| `certificates.download` | `GET /v1/certificates/{certificate_id}/chain` | `widar certificates download` | `certificates_download` | `certificates.download` in all eight | `/docs/certificates#download-a-certificate` |
| `compliance.export` | `GET /v1/compliance/export` | `widar compliance export` | `compliance_export` | `compliance.export` in all eight | `/docs/compliance#export-the-checks` |
| `compliance_packs.list` | `GET /v1/compliance/packs` | `widar compliance-packs list` | `compliance_packs_list` | `compliance_packs.list` in all eight | `/docs/compliance#list-compliance-packs` |
| `compliance_packs.update` | `PATCH /v1/compliance/packs/{system_id}` | `widar compliance-packs update` | `compliance_packs_update` | `compliance_packs.update` in all eight | `/docs/compliance#add-or-cancel-the-compliance-pack` |
| `connections.disconnect` | `DELETE /v1/connections/{connection_id}` | `widar connections disconnect` | `connections_disconnect` | `connections.disconnect` in all eight | `/docs/settings#disconnect-slack-or-teams` |
| `connections.list` | `GET /v1/connections` | `widar connections list` | `connections_list` | `connections.list` in all eight | `/docs/settings#list-the-connections` |
| `conversations.ask` | `POST /v1/assistant/messages` | `widar conversations ask` | `conversations_ask` | `conversations.ask` in all eight | `/docs/assistant#ask-the-assistant` |
| `conversations.delete` | `DELETE /v1/assistant/conversations/{conversation_id}` | `widar conversations delete` | `conversations_delete` | `conversations.delete` in all eight | `/docs/assistant#delete-a-conversation` |
| `conversations.get` | `GET /v1/assistant/conversations/{conversation_id}` | `widar conversations get` | `conversations_get` | `conversations.get` in all eight | `/docs/assistant#read-a-conversation` |
| `conversations.list` | `GET /v1/assistant/conversations` | `widar conversations list` | `conversations_list` | `conversations.list` in all eight | `/docs/assistant#list-your-conversations` |
| `conversations.save` | `PUT /v1/assistant/conversations/{conversation_id}` | `widar conversations save` | `conversations_save` | `conversations.save` in all eight | `/docs/assistant#keep-a-conversation` |
| `detection_settings.get` | `GET /v1/settings/detection` | `widar settings detection get` | `detection_settings_get` | `detection_settings.get` in all eight | `/docs/settings#read-the-detection-settings` |
| `disclosure_kits.assets` | `GET /v1/systems/{system_id}/disclosure_kit/assets` | `widar disclosure-kits assets` | `disclosure_kits_assets` | `disclosure_kits.assets` in all eight | `/docs/disclose#download-the-label-assets` |
| `downloads.list` | `GET /v1/downloads` | `widar downloads list` | `downloads_list` | `downloads.list` in all eight | `/docs/downloads#list-downloads` |
| `enrolment_tokens.list` | `GET /v1/enrolment_tokens` | `widar enrolment-tokens list` | `enrolment_tokens_list` | `enrolment_tokens.list` in all eight | `/docs/certificates#list-acme-and-est-credentials` |
| `enrolment_tokens.revoke` | `POST /v1/enrolment_tokens/{enrolment_token_id}/revoke` | `widar enrolment-tokens revoke` | `enrolment_tokens_revoke` | `enrolment_tokens.revoke` in all eight | `/docs/certificates#revoke-an-acme-or-est-credential` |
| `evidence_packs.list` | `GET /v1/evidence_packs` | `widar evidence-packs list` | `evidence_packs_list` | `evidence_packs.list` in all eight | `/docs/evidence#list-evidence-packs` |
| `evidence_shares.list` | `GET /v1/evidence_packs/{evidence_pack_id}/shares` | `widar evidence-shares list` | `evidence_shares_list` | `evidence_shares.list` in all eight | `/docs/evidence#list-shares` |
| `evidence_shares.revoke` | `POST /v1/evidence_packs/{evidence_pack_id}/shares/{share_id}/revoke` | `widar evidence-shares revoke` | `evidence_shares_revoke` | `evidence_shares.revoke` in all eight | `/docs/evidence#revoke-a-share` |
| `external_schemes.list` | `GET /v1/external_schemes` | `widar external-schemes list` | `external_schemes_list` | `external_schemes.list` in all eight | `/docs/detection#list-the-external-schemes` |
| `held_items.list` | `GET /v1/billing/held_items` | `widar billing held` | `held_items_list` | `held_items.list` in all eight | `/docs/billing#list-held-work` |
| `install_manifests.create` | `POST /v1/installs/{install_id}/manifests` | within another entry's | within another entry's | `install_manifests.create` in all eight | `/docs/badge#send-a-sidecar-or-self-hosted-install-s-finished-manifest-for-recovery` |
| `install_signatures.create` | `POST /v1/installs/{install_id}/signatures` | within another entry's | within another entry's | `install_signatures.create` in all eight | `/docs/badge#sign-a-claim-s-digest-for-a-sidecar-or-self-hosted-install-with-its-system-s-certificate` |
| `installs.enrol` | `POST /v1/installs/enrol` | within another entry's | within another entry's | `installs.enrol` in all eight | `/docs/badge#enrol-a-sidecar-or-a-self-hosted-install-with-an-enrolment-token` |
| `installs.keys` | `GET /v1/installs/{install_id}/keys` | within another entry's | within another entry's | `installs.keys` in all eight | `/docs/badge#fetch-an-install-s-watermark-keys` |
| `installs.records` | `POST /v1/installs/{install_id}/records` | within another entry's | within another entry's | `installs.records` in all eight | `/docs/badge#send-an-install-s-output-records` |
| `installs.register` | `POST /v1/installs` | within another entry's | within another entry's | `installs.register` in all eight | `/docs/badge#register-a-running-install` |
| `installs.report` | `POST /v1/installs/{install_id}/reports` | within another entry's | within another entry's | `installs.report` in all eight | `/docs/badge#report-an-install-s-usage` |
| `licensees.create` | `POST /v1/systems/{system_id}/licensees` | `widar licensees create` | `licensees_create` | `licensees.create` in all eight | `/docs/evidence#add-a-licensee-record` |
| `licensees.list` | `GET /v1/systems/{system_id}/licensees` | `widar licensees list` | `licensees_list` | `licensees.list` in all eight | `/docs/evidence#list-licensee-records` |
| `manifests.download` | `GET /v1/manifests/{manifest_id}/c2pa` | `widar manifests download` | `manifests_download` | `manifests.download` in all eight | `/docs/mark-records#download-a-manifest` |
| `hosted_manifests.get` | `GET /v1/public/manifests/{public_id}` | `widar manifests fetch` | `hosted_manifests_get` | `hosted_manifests.get` in all eight | `/docs/mark-records#fetch-a-hosted-manifest` |
| `marking_batches.list` | `GET /v1/marking_batches` | `widar marking-batches list` | `marking_batches_list` | `marking_batches.list` in all eight | `/docs/documents#list-batches` |
| `marking.export` | `GET /v1/marking/export` | `widar marking export` | `marking_export` | `marking.export` in all eight | `/docs/marking#export-marking-volume` |
| `marking_failures.get` | `GET /v1/marking_failures/{failure_id}` | `widar marking-failures get` | `marking_failures_get` | `marking_failures.get` in all eight | `/docs/marking#read-a-marking-failure` |
| `mcp_server.get` | `GET /v1/mcp_server` | `widar mcp config` | `mcp_server_get` | `mcp_server.get` in all eight | `/docs/mcp#connect-the-mcp-server` |
| `member_listing.withdraw` | `POST /v1/member_listing/withdraw` | `widar member-listing withdraw` | `member_listing_withdraw` | `member_listing.withdraw` in all eight | `/docs/member-directory#withdraw-from-review` |
| `partner_brand.get` | `GET /v1/partner/brand` | `widar partner-brand get` | `partner_brand_get` | `partner_brand.get` in all eight | `/docs/white-label#read-your-brand` |
| `partner_brand.update` | `PATCH /v1/partner/brand` | `widar partner-brand update` | `partner_brand_update` | `partner_brand.update` in all eight | `/docs/white-label#set-your-brand` |
| `partner_revenue_share.get` | `GET /v1/partner/revenue_share` | `widar partner-revenue-share get` | `partner_revenue_share_get` | `partner_revenue_share.get` in all eight | `/docs/white-label#read-your-revenue-share` |
| `partner_revenue_share.statement` | `GET /v1/partner/revenue_share/{period}/statement` | `widar partner-revenue-share statement` | `partner_revenue_share_statement` | `partner_revenue_share.statement` in all eight | `/docs/white-label#download-a-statement` |
| `partner_workspaces.create` | `POST /v1/partner/workspaces` | `widar partner-workspaces create` | `partner_workspaces_create` | `partner_workspaces.create` in all eight | `/docs/white-label#add-an-end-customer` |
| `partner_workspaces.get` | `GET /v1/partner/workspaces/{workspace_id}` | `widar partner-workspaces get` | `partner_workspaces_get` | `partner_workspaces.get` in all eight | `/docs/white-label#read-an-end-customer` |
| `partner_workspaces.list` | `GET /v1/partner/workspaces` | `widar partner-workspaces list` | `partner_workspaces_list` | `partner_workspaces.list` in all eight | `/docs/white-label#list-your-end-customers` |
| `partner_workspaces.resume` | `POST /v1/partner/workspaces/{workspace_id}/resume` | `widar partner-workspaces resume` | `partner_workspaces_resume` | `partner_workspaces.resume` in all eight | `/docs/white-label#resume-an-end-customer` |
| `partner_workspaces.suspend` | `POST /v1/partner/workspaces/{workspace_id}/suspend` | `widar partner-workspaces suspend` | `partner_workspaces_suspend` | `partner_workspaces.suspend` in all eight | `/docs/white-label#suspend-an-end-customer` |
| `policies.discard` | `DELETE /v1/policies/{policy_id}` | `widar policies discard` | `policies_discard` | `policies.discard` in all eight | `/docs/policies#discard-a-policy-draft` |
| `policies.get` | `GET /v1/policies/{policie_id}` | `widar policies get` | `policies_get` | `policies.get` in all eight | `/docs/badge#get-a-policy-version` |
| `policies.update` | `PATCH /v1/policies/{policy_id}` | `widar policies update` | `policies_update` | `policies.update` in all eight | `/docs/policies#edit-a-policy-draft` |
| `shared_results.get` | `GET /v1/public/shared_results/{slug}` | `widar shared-results get` | `shared_results_get` | `shared_results.get` in all eight | `/docs/badge#read-a-shared-result` |
| `evidence_shares.open` | `GET /v1/public/shares/{token}` | `widar evidence-shares open` | `evidence_shares_open` | `evidence_shares.open` in all eight | `/docs/evidence#download-a-shared-evidence-export` |
| `evidence_shares.view` | `GET /v1/public/shares/{token}/view` | `widar evidence-shares view` | `evidence_shares_view` | `evidence_shares.view` in all eight | `/docs/evidence#read-a-shared-evidence-export` |
| `public_verify_pages.get` | `GET /v1/public/verify_pages/{slug}` | `widar verify-pages show` | `public_verify_pages_get` | `public_verify_pages.get` in all eight | `/docs/detect#read-a-verify-page` |
| `renewal_agents.list` | `GET /v1/renewal_agents` | `widar renewal-agents list` | `renewal_agents_list` | `renewal_agents.list` in all eight | `/docs/certificates#list-renewal-daemons` |
| `sales_meetings.list` | `GET /v1/sales_meetings` | `widar sales meetings` | `sales_meetings_list` | `sales_meetings.list` in all eight | `/docs/billing#list-meetings-with-sales` |
| `sales_meetings.slots` | `GET /v1/sales_meetings/slots` | `widar sales slots` | `sales_meetings_slots` | `sales_meetings.slots` in all eight | `/docs/billing#list-times-to-meet-sales` |
| `search.query` | `GET /v1/search` | `widar search` | `search_query` | `search.query` in all eight | `/docs/search#search-the-workspace` |
| `setup.update` | `PATCH /v1/setup` | `widar setup update` | `setup_update` | `setup.update` in all eight | `/docs/overview#answer-a-setup-step` |
| `setup_steps.dismiss` | `POST /v1/overview/setup/{step}/dismiss` | `widar setup-steps dismiss` | `setup_steps_dismiss` | `setup_steps.dismiss` in all eight | `/docs/overview#dismiss-a-setup-step` |
| `setup_steps.restore` | `POST /v1/overview/setup/{step}/restore` | `widar setup-steps restore` | `setup_steps_restore` | `setup_steps.restore` in all eight | `/docs/overview#bring-back-a-setup-step` |
| `signed_documents.get` | `GET /v1/signed_documents/{signed_document_id}` | `widar signed-documents get` | `signed_documents_get` | `signed_documents.get` in all eight | `/docs/documents#read-a-signed-document` |
| `signing_log.export` | `GET /v1/signing_log/export` | `widar signing-log export` | `signing_log_export` | `signing_log.export` in all eight | `/docs/documents#export-the-signing-log` |
| `recover.by_binding_query` | `GET /c2pa/softbinding/matches/byBinding` | `widar recover by-binding-query` | `recover_by_binding_query` | `recover.by_binding_query` in all eight | `/docs/badge#find-manifests-by-a-soft-binding-value` |
| `support_tickets.create` | `POST /v1/support/tickets` | `widar support tickets create` | `support_tickets_create` | `support_tickets.create` in all eight | `/docs/support#open-a-support-ticket` |
| `support_tickets.list` | `GET /v1/support/tickets` | `widar support tickets list` | `support_tickets_list` | `support_tickets.list` in all eight | `/docs/support#list-your-support-tickets` |
| `timestamp_authority.get` | `GET /v1/timestamp_authority` | `widar timestamps endpoint` | `timestamp_authority_get` | `timestamp_authority.get` in all eight | `/docs/timestamps#the-timestamp-endpoint` |
| `timestamps.create` | `POST /v1/timestamps` | `widar timestamps create` | `timestamps_create` | `timestamps.create` in all eight | `/docs/badge#timestamp-a-hash-a-classical-token-a-post-quantum-one-or-both` |
| `timestamps.verify` | `POST /v1/timestamps/verify` | `widar timestamps verify` | `timestamps_verify` | `timestamps.verify` in all eight | `/docs/badge#verify-a-timestamp-token-against-widar-s-roots` |
| `upgrade_requests.list` | `GET /v1/upgrade_requests` | `widar upgrade-requests list` | `upgrade_requests_list` | `upgrade_requests.list` in all eight | `/docs/billing#list-upgrade-requests` |
| `verifications.export` | `GET /v1/verifications/export` | `widar verifications export` | `verifications_export` | `verifications.export` in all eight | `/docs/verifications#export-verifications` |
| `verifications.unshare` | `DELETE /v1/verifications/{verification_id}/share` | `widar verifications unshare` | `verifications_unshare` | `verifications.unshare` in all eight | `/docs/badge#stop-sharing-a-verification-s-result` |
| `verify_pages.create` | `POST /v1/verify_pages` | `widar verify-pages create` | `verify_pages_create` | `verify_pages.create` in all eight | `/docs/badge#create-a-system-s-verify-page` |
| `watermark_keys.list_imported` | `GET /v1/watermark_keys` | `widar watermark-keys list-imported` | `watermark_keys_list_imported` | `watermark_keys.list_imported` in all eight | `/docs/detection#list-registered-and-imported-keys` |
| `watermark_keys.reply` | `POST /v1/watermark_keys/{watermark_key_id}/messages` | `widar watermark-keys reply` | `watermark_keys_reply` | `watermark_keys.reply` in all eight | `/docs/detection#reply-to-staff` |
