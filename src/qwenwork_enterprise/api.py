# Generated. Do not edit.
from __future__ import annotations
from typing import Any
from .core import Client, Resource, UploadResource, RequestOptions, Response, EventStream
from . import models
class AppSessionsEventsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, session_id: str | int, params: models.AppSessionsEventsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppSessionsEventsListResponse]:
        return self._client.request('appClaudeListEvents', {'session_id': session_id}, params, options)
    def iterate(self, session_id: str | int, params: models.AppSessionsEventsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('appClaudeListEvents', {'session_id': session_id}, params, options)
    def send(self, session_id: str | int, params: models.AppSessionsEventsSendParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppSessionsEventsSendResponse]:
        return self._client.request('appClaudeSendEvents', {'session_id': session_id}, params, options)
    def stream(self, session_id: str | int, params: models.AppSessionsEventsStreamParams | None = None, *, options: RequestOptions | None = None) -> EventStream:
        return self._client.request('appClaudeStreamEvents', {'session_id': session_id}, params, options)
class AppSessionsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.events = AppSessionsEventsResource(client)
    def list(self, params: models.AppSessionsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppSessionsListResponse]:
        return self._client.request('appClaudeListSessions', {}, params, options)
    def iterate(self, params: models.AppSessionsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('appClaudeListSessions', {}, params, options)
    def create(self, params: models.AppSessionsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppSessionsCreateResponse]:
        return self._client.request('appClaudeCreateSession', {}, params, options)
    def delete(self, session_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppSessionsDeleteResponse]:
        return self._client.request('appClaudeDeleteSession', {'session_id': session_id}, None, options)
    def retrieve(self, session_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppSessionsRetrieveResponse]:
        return self._client.request('appClaudeGetSession', {'session_id': session_id}, None, options)
    def update(self, session_id: str | int, params: models.AppSessionsUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppSessionsUpdateResponse]:
        return self._client.request('appClaudeUpdateSession', {'session_id': session_id}, params, options)
class AppAgentsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AppAgentsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppAgentsListResponse]:
        return self._client.request('appClaudeListAgents', {}, params, options)
    def iterate(self, params: models.AppAgentsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('appClaudeListAgents', {}, params, options)
    def retrieve(self, agent_id: str | int, params: models.AppAgentsRetrieveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppAgentsRetrieveResponse]:
        return self._client.request('appClaudeGetAgent', {'agent_id': agent_id}, params, options)
class AppFeedbackImagesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def upload(self, params: models.AppFeedbackImagesUploadParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppFeedbackImagesUploadResponse]:
        return self._client.request('appUploadFeedbackImages', {}, params, options)
class AppFeedbackHistoryResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AppFeedbackHistoryListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppFeedbackHistoryListResponse]:
        return self._client.request('appListFeedbackHistory', {}, params, options)
    def iterate(self, params: models.AppFeedbackHistoryListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('appListFeedbackHistory', {}, params, options)
class AppFeedbackResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.history = AppFeedbackHistoryResource(client)
        self.images = AppFeedbackImagesResource(client)
    def create(self, params: models.AppFeedbackCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppFeedbackCreateResponse]:
        return self._client.request('appCreateFeedback', {}, params, options)
class AppDriveSharesPreviewResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, share_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppDriveSharesPreviewRetrieveResponse]:
        return self._client.request('app-get-shares-share_id-preview', {'share_id': share_id}, None, options)
class AppDriveSharesMetaResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, share_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppDriveSharesMetaRetrieveResponse]:
        return self._client.request('app-get-shares-share_id-meta', {'share_id': share_id}, None, options)
class AppDriveSharesDownloadResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, share_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppDriveSharesDownloadRetrieveResponse]:
        return self._client.request('app-get-shares-share_id-download', {'share_id': share_id}, None, options)
class AppDriveSharesContentResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, share_id: str | int, params: models.AppDriveSharesContentRetrieveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveSharesContentRetrieveResponse]:
        return self._client.request('app-get-shares-share_id-content', {'share_id': share_id}, params, options)
class AppDriveSharesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.content = AppDriveSharesContentResource(client)
        self.download = AppDriveSharesDownloadResource(client)
        self.meta = AppDriveSharesMetaResource(client)
        self.preview = AppDriveSharesPreviewResource(client)
class AppDriveSearchResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AppDriveSearchListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveSearchListResponse]:
        return self._client.request('app-get-search', {}, params, options)
    def iterate(self, params: models.AppDriveSearchListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('app-get-search', {}, params, options)
    def head(self, params: models.AppDriveSearchHeadParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveSearchHeadResponse]:
        return self._client.request('app-head-search', {}, params, options)
class AppDriveQuotaResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, *, options: RequestOptions | None = None) -> Response[models.AppDriveQuotaRetrieveResponse]:
        return self._client.request('app-get-quota', {}, None, options)
class AppDriveFilesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, params: models.AppDriveFilesRetrieveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveFilesRetrieveResponse]:
        return self._client.request('appGetDriveFile', {}, params, options)
    def head(self, params: models.AppDriveFilesHeadParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveFilesHeadResponse]:
        return self._client.request('app-head-files', {}, params, options)
    def update(self, params: models.AppDriveFilesUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveFilesUpdateResponse]:
        return self._client.request('app-patch-files', {}, params, options)
    def delete(self, params: models.AppDriveFilesDeleteParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveFilesDeleteResponse]:
        return self._client.request('app-delete-files', {}, params, options)
class AppDriveDirectoriesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AppDriveDirectoriesListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveDirectoriesListResponse]:
        return self._client.request('app-get-directories', {}, params, options)
    def iterate(self, params: models.AppDriveDirectoriesListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('app-get-directories', {}, params, options)
    def retrieve(self, path: str | int, params: models.AppDriveDirectoriesRetrieveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveDirectoriesRetrieveResponse]:
        return self._client.request('app-get-directories-path', {'path': path}, params, options)
    def head(self, path: str | int, params: models.AppDriveDirectoriesHeadParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveDirectoriesHeadResponse]:
        return self._client.request('app-head-directories-path', {'path': path}, params, options)
    def update(self, path: str | int, params: models.AppDriveDirectoriesUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveDirectoriesUpdateResponse]:
        return self._client.request('app-post-directories-path', {'path': path}, params, options)
class AppDriveDirectUploadsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, params: models.AppDriveDirectUploadsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveDirectUploadsCreateResponse]:
        return self._client.request('appCreateDriveDirectUpload', {}, params, options)
    def delete(self, session_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppDriveDirectUploadsDeleteResponse]:
        return self._client.request('appCancelDriveDirectUpload', {'session_id': session_id}, None, options)
    def complete(self, session_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppDriveDirectUploadsCompleteResponse]:
        return self._client.request('appCompleteDriveDirectUpload', {'session_id': session_id}, None, options)
class AppDriveArtifactsShareResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, resource_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppDriveArtifactsShareRetrieveResponse]:
        return self._client.request('app-get-artifacts-resource_id-share', {'resource_id': resource_id}, None, options)
    def update(self, resource_id: str | int, params: models.AppDriveArtifactsShareUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveArtifactsShareUpdateResponse]:
        return self._client.request('app-put-artifacts-resource_id-share', {'resource_id': resource_id}, params, options)
    def delete(self, resource_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppDriveArtifactsShareDeleteResponse]:
        return self._client.request('app-delete-artifacts-resource_id-share', {'resource_id': resource_id}, None, options)
class AppDriveArtifactsPreviewResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, resource_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppDriveArtifactsPreviewRetrieveResponse]:
        return self._client.request('app-get-artifacts-resource_id-preview', {'resource_id': resource_id}, None, options)
class AppDriveArtifactsOriginResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, resource_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppDriveArtifactsOriginRetrieveResponse]:
        return self._client.request('app-get-artifacts-resource_id-origin', {'resource_id': resource_id}, None, options)
class AppDriveArtifactsDownloadResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, resource_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppDriveArtifactsDownloadRetrieveResponse]:
        return self._client.request('app-get-artifacts-resource_id-download', {'resource_id': resource_id}, None, options)
class AppDriveArtifactsThumbnailsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def batch_Create(self, params: models.AppDriveArtifactsThumbnailsBatchCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveArtifactsThumbnailsBatchCreateResponse]:
        return self._client.request('app-post-artifacts-thumbnails-batch-create', {}, params, options)
    def batch_Get(self, params: models.AppDriveArtifactsThumbnailsBatchGetParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveArtifactsThumbnailsBatchGetResponse]:
        return self._client.request('app-post-artifacts-thumbnails-batch-get', {}, params, options)
class AppDriveArtifactsThumbnailOperationsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, operation_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppDriveArtifactsThumbnailOperationsRetrieveResponse]:
        return self._client.request('app-get-artifacts-thumbnail-operations-operation_id', {'operation_id': operation_id}, None, options)
class AppDriveArtifactsFavoritesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def update(self, params: models.AppDriveArtifactsFavoritesUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveArtifactsFavoritesUpdateResponse]:
        return self._client.request('app-put-artifacts-favorites', {}, params, options)
    def batch_Get(self, params: models.AppDriveArtifactsFavoritesBatchGetParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveArtifactsFavoritesBatchGetResponse]:
        return self._client.request('app-post-artifacts-favorites-batch-get', {}, params, options)
class AppDriveArtifactsCategoriesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, *, options: RequestOptions | None = None) -> Response[models.AppDriveArtifactsCategoriesRetrieveResponse]:
        return self._client.request('app-get-artifacts-categories', {}, None, options)
class AppDriveArtifactsCapabilitiesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, *, options: RequestOptions | None = None) -> Response[models.AppDriveArtifactsCapabilitiesRetrieveResponse]:
        return self._client.request('app-get-artifacts-capabilities', {}, None, options)
class AppDriveArtifactsAccessesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, params: models.AppDriveArtifactsAccessesCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveArtifactsAccessesCreateResponse]:
        return self._client.request('app-post-artifacts-accesses', {}, params, options)
    def batch_Get(self, params: models.AppDriveArtifactsAccessesBatchGetParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveArtifactsAccessesBatchGetResponse]:
        return self._client.request('app-post-artifacts-accesses-batch-get', {}, params, options)
class AppDriveArtifactsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.accesses = AppDriveArtifactsAccessesResource(client)
        self.capabilities = AppDriveArtifactsCapabilitiesResource(client)
        self.categories = AppDriveArtifactsCategoriesResource(client)
        self.favorites = AppDriveArtifactsFavoritesResource(client)
        self.thumbnail_Operations = AppDriveArtifactsThumbnailOperationsResource(client)
        self.thumbnails = AppDriveArtifactsThumbnailsResource(client)
        self.download = AppDriveArtifactsDownloadResource(client)
        self.origin = AppDriveArtifactsOriginResource(client)
        self.preview = AppDriveArtifactsPreviewResource(client)
        self.share = AppDriveArtifactsShareResource(client)
    def list(self, params: models.AppDriveArtifactsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveArtifactsListResponse]:
        return self._client.request('app-get-artifacts', {}, params, options)
    def iterate(self, params: models.AppDriveArtifactsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('app-get-artifacts', {}, params, options)
    def retrieve(self, resource_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppDriveArtifactsRetrieveResponse]:
        return self._client.request('app-get-artifacts-resource_id', {'resource_id': resource_id}, None, options)
    def update(self, resource_id: str | int, params: models.AppDriveArtifactsUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveArtifactsUpdateResponse]:
        return self._client.request('app-patch-artifacts-resource_id', {'resource_id': resource_id}, params, options)
    def delete(self, resource_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppDriveArtifactsDeleteResponse]:
        return self._client.request('app-delete-artifacts-resource_id', {'resource_id': resource_id}, None, options)
class AppDriveResource(UploadResource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.artifacts = AppDriveArtifactsResource(client)
        self.direct_Uploads = AppDriveDirectUploadsResource(client)
        self.directories = AppDriveDirectoriesResource(client)
        self.files = AppDriveFilesResource(client)
        self.quota = AppDriveQuotaResource(client)
        self.search = AppDriveSearchResource(client)
        self.shares = AppDriveSharesResource(client)
    def copy(self, path: str | int, params: models.AppDriveCopyParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveCopyResponse]:
        return self._client.request('app-post-copy-path', {'path': path}, params, options)
class AppQuotaResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, *, options: RequestOptions | None = None) -> Response[models.AppQuotaRetrieveResponse]:
        return self._client.request('consoleGetPersonalQuota', {}, None, options)
class AppBillingsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AppBillingsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppBillingsListResponse]:
        return self._client.request('appListBillingHistory', {}, params, options)
class AppAiAssetsSkillsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AppAiAssetsSkillsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsSkillsListResponse]:
        return self._client.request('appListAIAssetSkills', {}, params, options)
    def iterate(self, params: models.AppAiAssetsSkillsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('appListAIAssetSkills', {}, params, options)
    def retrieve(self, origin: str | int, id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsSkillsRetrieveResponse]:
        return self._client.request('appGetAIAssetSkills', {'origin': origin, 'id': id}, None, options)
class AppAiAssetsSkillSubmissionsUploadCredentialsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, params: models.AppAiAssetsSkillSubmissionsUploadCredentialsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsSkillSubmissionsUploadCredentialsCreateResponse]:
        return self._client.request('appCreateSkillSubmissionUpload', {}, params, options)
class AppAiAssetsSkillSubmissionsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.upload_Credentials = AppAiAssetsSkillSubmissionsUploadCredentialsResource(client)
    def list(self, params: models.AppAiAssetsSkillSubmissionsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsSkillSubmissionsListResponse]:
        return self._client.request('appListSkillSubmissions', {}, params, options)
    def iterate(self, params: models.AppAiAssetsSkillSubmissionsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('appListSkillSubmissions', {}, params, options)
    def create(self, params: models.AppAiAssetsSkillSubmissionsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsSkillSubmissionsCreateResponse]:
        return self._client.request('appCreateSkillSubmission', {}, params, options)
    def retrieve(self, id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsSkillSubmissionsRetrieveResponse]:
        return self._client.request('appGetSkillSubmission', {'id': id}, None, options)
    def cancel(self, id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsSkillSubmissionsCancelResponse]:
        return self._client.request('appCancelSkillSubmission', {'id': id}, None, options)
class AppAiAssetsPreferencesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, resource_type: str | int, origin: str | int, id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsPreferencesRetrieveResponse]:
        return self._client.request('appGetAIAssetPreference', {'resource_type': resource_type, 'origin': origin, 'id': id}, None, options)
    def update(self, resource_type: str | int, origin: str | int, id: str | int, params: models.AppAiAssetsPreferencesUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsPreferencesUpdateResponse]:
        return self._client.request('appSetAIAssetPreference', {'resource_type': resource_type, 'origin': origin, 'id': id}, params, options)
class AppAiAssetsInstallationsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AppAiAssetsInstallationsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsInstallationsListResponse]:
        return self._client.request('appListAIAssetInstallations', {}, params, options)
    def iterate(self, params: models.AppAiAssetsInstallationsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('appListAIAssetInstallations', {}, params, options)
    def create(self, params: models.AppAiAssetsInstallationsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsInstallationsCreateResponse]:
        return self._client.request('appInstallAIAsset', {}, params, options)
    def delete(self, resource_type: str | int, origin: str | int, id: str | int, params: models.AppAiAssetsInstallationsDeleteParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsInstallationsDeleteResponse]:
        return self._client.request('appUninstallAIAsset', {'resource_type': resource_type, 'origin': origin, 'id': id}, params, options)
class AppAiAssetsExpertKitsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AppAiAssetsExpertKitsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsExpertKitsListResponse]:
        return self._client.request('appListAIAssetExpertKits', {}, params, options)
    def iterate(self, params: models.AppAiAssetsExpertKitsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('appListAIAssetExpertKits', {}, params, options)
    def retrieve(self, origin: str | int, id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsExpertKitsRetrieveResponse]:
        return self._client.request('appGetAIAssetExpertKits', {'origin': origin, 'id': id}, None, options)
class AppAiAssetsExpertKitSubmissionsUploadCredentialsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, params: models.AppAiAssetsExpertKitSubmissionsUploadCredentialsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsExpertKitSubmissionsUploadCredentialsCreateResponse]:
        return self._client.request('appCreateExpertKitSubmissionUpload', {}, params, options)
class AppAiAssetsExpertKitSubmissionsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.upload_Credentials = AppAiAssetsExpertKitSubmissionsUploadCredentialsResource(client)
    def list(self, params: models.AppAiAssetsExpertKitSubmissionsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsExpertKitSubmissionsListResponse]:
        return self._client.request('appListExpertKitSubmissions', {}, params, options)
    def iterate(self, params: models.AppAiAssetsExpertKitSubmissionsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('appListExpertKitSubmissions', {}, params, options)
    def create(self, params: models.AppAiAssetsExpertKitSubmissionsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsExpertKitSubmissionsCreateResponse]:
        return self._client.request('appCreateExpertKitSubmission', {}, params, options)
    def retrieve(self, id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsExpertKitSubmissionsRetrieveResponse]:
        return self._client.request('appGetExpertKitSubmission', {'id': id}, None, options)
    def cancel(self, id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsExpertKitSubmissionsCancelResponse]:
        return self._client.request('appCancelExpertKitSubmission', {'id': id}, None, options)
class AppAiAssetsConnectorsConnectionResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, origin: str | int, id: str | int, params: models.AppAiAssetsConnectorsConnectionRetrieveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsConnectorsConnectionRetrieveResponse]:
        return self._client.request('appGetConnectorConnection', {'origin': origin, 'id': id}, params, options)
    def delete(self, origin: str | int, id: str | int, params: models.AppAiAssetsConnectorsConnectionDeleteParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsConnectorsConnectionDeleteResponse]:
        return self._client.request('appDisconnectConnector', {'origin': origin, 'id': id}, params, options)
class AppAiAssetsConnectorsConnectSessionsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, origin: str | int, id: str | int, params: models.AppAiAssetsConnectorsConnectSessionsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsConnectorsConnectSessionsCreateResponse]:
        return self._client.request('appCreateConnectorConnectSession', {'origin': origin, 'id': id}, params, options)
class AppAiAssetsConnectorsAuthorizationAttemptsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def delete(self, origin: str | int, id: str | int, attempt_id: str | int, params: models.AppAiAssetsConnectorsAuthorizationAttemptsDeleteParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsConnectorsAuthorizationAttemptsDeleteResponse]:
        return self._client.request('appCancelConnectorAuthorization', {'origin': origin, 'id': id, 'attempt_id': attempt_id}, params, options)
    def complete(self, origin: str | int, id: str | int, attempt_id: str | int, params: models.AppAiAssetsConnectorsAuthorizationAttemptsCompleteParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsConnectorsAuthorizationAttemptsCompleteResponse]:
        return self._client.request('appCompleteConnectorAuthorization', {'origin': origin, 'id': id, 'attempt_id': attempt_id}, params, options)
class AppAiAssetsConnectorsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.authorization_Attempts = AppAiAssetsConnectorsAuthorizationAttemptsResource(client)
        self.connect_Sessions = AppAiAssetsConnectorsConnectSessionsResource(client)
        self.connection = AppAiAssetsConnectorsConnectionResource(client)
    def list(self, params: models.AppAiAssetsConnectorsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsConnectorsListResponse]:
        return self._client.request('appListAIAssetConnectors', {}, params, options)
    def iterate(self, params: models.AppAiAssetsConnectorsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('appListAIAssetConnectors', {}, params, options)
    def retrieve(self, origin: str | int, id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsConnectorsRetrieveResponse]:
        return self._client.request('appGetAIAssetConnectors', {'origin': origin, 'id': id}, None, options)
class AppAiAssetsBuiltinConnectorsInstallationsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, key: str | int, params: models.AppAiAssetsBuiltinConnectorsInstallationsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsBuiltinConnectorsInstallationsCreateResponse]:
        return self._client.request('appInstallBuiltinConnector', {'key': key}, params, options)
    def delete(self, key: str | int, params: models.AppAiAssetsBuiltinConnectorsInstallationsDeleteParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsBuiltinConnectorsInstallationsDeleteResponse]:
        return self._client.request('appUninstallBuiltinConnector', {'key': key}, params, options)
class AppAiAssetsBuiltinConnectorsConfigurationResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, key: str | int, params: models.AppAiAssetsBuiltinConnectorsConfigurationCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsBuiltinConnectorsConfigurationCreateResponse]:
        return self._client.request('appConfigureBuiltinConnector', {'key': key}, params, options)
class AppAiAssetsBuiltinConnectorsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.configuration = AppAiAssetsBuiltinConnectorsConfigurationResource(client)
        self.installations = AppAiAssetsBuiltinConnectorsInstallationsResource(client)
    def list(self, params: models.AppAiAssetsBuiltinConnectorsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsBuiltinConnectorsListResponse]:
        return self._client.request('appListBuiltinConnectors', {}, params, options)
    def retrieve(self, key: str | int, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsBuiltinConnectorsRetrieveResponse]:
        return self._client.request('appGetBuiltinConnector', {'key': key}, None, options)
class AppAiAssetsAgentsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AppAiAssetsAgentsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsAgentsListResponse]:
        return self._client.request('appListManagedAgents', {}, params, options)
    def iterate(self, params: models.AppAiAssetsAgentsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('appListManagedAgents', {}, params, options)
    def preflight(self, params: models.AppAiAssetsAgentsPreflightParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsAgentsPreflightResponse]:
        return self._client.request('appPreflightManagedAgent', {}, params, options)
    def retrieve(self, id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsAgentsRetrieveResponse]:
        return self._client.request('appGetManagedAgents', {'id': id}, None, options)
class AppAiAssetsAgentAuthorizationsVersionsConnectorsConnectionResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, agent_id: str | int, agent_version: str | int, origin: str | int, id: str | int, params: models.AppAiAssetsAgentAuthorizationsVersionsConnectorsConnectionRetrieveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsAgentAuthorizationsVersionsConnectorsConnectionRetrieveResponse]:
        return self._client.request('appGetManagedConnectorConnection', {'agent_id': agent_id, 'agent_version': agent_version, 'origin': origin, 'id': id}, params, options)
class AppAiAssetsAgentAuthorizationsVersionsConnectorsConnectSessionsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, agent_id: str | int, agent_version: str | int, origin: str | int, id: str | int, params: models.AppAiAssetsAgentAuthorizationsVersionsConnectorsConnectSessionsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsAgentAuthorizationsVersionsConnectorsConnectSessionsCreateResponse]:
        return self._client.request('appCreateManagedConnectorConnectSession', {'agent_id': agent_id, 'agent_version': agent_version, 'origin': origin, 'id': id}, params, options)
class AppAiAssetsAgentAuthorizationsVersionsConnectorsAuthorizationAttemptsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def delete(self, agent_id: str | int, agent_version: str | int, origin: str | int, id: str | int, attempt_id: str | int, params: models.AppAiAssetsAgentAuthorizationsVersionsConnectorsAuthorizationAttemptsDeleteParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsAgentAuthorizationsVersionsConnectorsAuthorizationAttemptsDeleteResponse]:
        return self._client.request('appCancelManagedConnectorAuthorization', {'agent_id': agent_id, 'agent_version': agent_version, 'origin': origin, 'id': id, 'attempt_id': attempt_id}, params, options)
    def complete(self, agent_id: str | int, agent_version: str | int, origin: str | int, id: str | int, attempt_id: str | int, params: models.AppAiAssetsAgentAuthorizationsVersionsConnectorsAuthorizationAttemptsCompleteParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsAgentAuthorizationsVersionsConnectorsAuthorizationAttemptsCompleteResponse]:
        return self._client.request('appCompleteManagedConnectorAuthorization', {'agent_id': agent_id, 'agent_version': agent_version, 'origin': origin, 'id': id, 'attempt_id': attempt_id}, params, options)
class AppAiAssetsAgentAuthorizationsVersionsConnectorsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.authorization_Attempts = AppAiAssetsAgentAuthorizationsVersionsConnectorsAuthorizationAttemptsResource(client)
        self.connect_Sessions = AppAiAssetsAgentAuthorizationsVersionsConnectorsConnectSessionsResource(client)
        self.connection = AppAiAssetsAgentAuthorizationsVersionsConnectorsConnectionResource(client)
class AppAiAssetsAgentAuthorizationsVersionsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.connectors = AppAiAssetsAgentAuthorizationsVersionsConnectorsResource(client)
class AppAiAssetsAgentAuthorizationsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.versions = AppAiAssetsAgentAuthorizationsVersionsResource(client)
class AppAiAssetsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.agent_Authorizations = AppAiAssetsAgentAuthorizationsResource(client)
        self.agents = AppAiAssetsAgentsResource(client)
        self.builtin_Connectors = AppAiAssetsBuiltinConnectorsResource(client)
        self.connectors = AppAiAssetsConnectorsResource(client)
        self.expert_Kit_Submissions = AppAiAssetsExpertKitSubmissionsResource(client)
        self.expert_Kits = AppAiAssetsExpertKitsResource(client)
        self.installations = AppAiAssetsInstallationsResource(client)
        self.preferences = AppAiAssetsPreferencesResource(client)
        self.skill_Submissions = AppAiAssetsSkillSubmissionsResource(client)
        self.skills = AppAiAssetsSkillsResource(client)
class AppSchedulerTasksSessionsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, task_id: str | int, params: models.AppSchedulerTasksSessionsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppSchedulerTasksSessionsListResponse]:
        return self._client.request('list-scheduled-task-sessions', {'task_id': task_id}, params, options)
    def iterate(self, task_id: str | int, params: models.AppSchedulerTasksSessionsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('list-scheduled-task-sessions', {'task_id': task_id}, params, options)
class AppSchedulerTasksExecutionsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, task_id: str | int, params: models.AppSchedulerTasksExecutionsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppSchedulerTasksExecutionsListResponse]:
        return self._client.request('list-single-scheduled-task-executions', {'task_id': task_id}, params, options)
    def iterate(self, task_id: str | int, params: models.AppSchedulerTasksExecutionsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('list-single-scheduled-task-executions', {'task_id': task_id}, params, options)
class AppSchedulerTasksResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.executions = AppSchedulerTasksExecutionsResource(client)
        self.sessions = AppSchedulerTasksSessionsResource(client)
    def list(self, params: models.AppSchedulerTasksListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppSchedulerTasksListResponse]:
        return self._client.request('list-single-scheduled-tasks', {}, params, options)
    def iterate(self, params: models.AppSchedulerTasksListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('list-single-scheduled-tasks', {}, params, options)
    def create(self, params: models.AppSchedulerTasksCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppSchedulerTasksCreateResponse]:
        return self._client.request('create-single-scheduled-task', {}, params, options)
    def retrieve(self, task_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppSchedulerTasksRetrieveResponse]:
        return self._client.request('get-single-scheduled-task', {'task_id': task_id}, None, options)
    def update(self, task_id: str | int, params: models.AppSchedulerTasksUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppSchedulerTasksUpdateResponse]:
        return self._client.request('update-scheduled-task', {'task_id': task_id}, params, options)
    def delete(self, task_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppSchedulerTasksDeleteResponse]:
        return self._client.request('delete-single-scheduled-task', {'task_id': task_id}, None, options)
    def pause(self, task_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppSchedulerTasksPauseResponse]:
        return self._client.request('pause-single-scheduled-task', {'task_id': task_id}, None, options)
    def resume(self, task_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppSchedulerTasksResumeResponse]:
        return self._client.request('resume-single-scheduled-task', {'task_id': task_id}, None, options)
    def run_Once(self, task_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppSchedulerTasksRunOnceResponse]:
        return self._client.request('run-scheduled-task-once', {'task_id': task_id}, None, options)
class AppSchedulerSessionGroupsSessionsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, task_id: str | int, params: models.AppSchedulerSessionGroupsSessionsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppSchedulerSessionGroupsSessionsListResponse]:
        return self._client.request('list-scheduled-session-group-items', {'task_id': task_id}, params, options)
    def iterate(self, task_id: str | int, params: models.AppSchedulerSessionGroupsSessionsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('list-scheduled-session-group-items', {'task_id': task_id}, params, options)
class AppSchedulerSessionGroupsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.sessions = AppSchedulerSessionGroupsSessionsResource(client)
    def list(self, params: models.AppSchedulerSessionGroupsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppSchedulerSessionGroupsListResponse]:
        return self._client.request('list-scheduled-session-groups', {}, params, options)
    def iterate(self, params: models.AppSchedulerSessionGroupsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('list-scheduled-session-groups', {}, params, options)
    def delete(self, task_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppSchedulerSessionGroupsDeleteResponse]:
        return self._client.request('delete-scheduled-session-group', {'task_id': task_id}, None, options)
class AppSchedulerExecutionsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AppSchedulerExecutionsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppSchedulerExecutionsListResponse]:
        return self._client.request('list-scheduled-executions', {}, params, options)
    def iterate(self, params: models.AppSchedulerExecutionsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('list-scheduled-executions', {}, params, options)
    def rerun(self, execution_id: str | int, params: models.AppSchedulerExecutionsRerunParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppSchedulerExecutionsRerunResponse]:
        return self._client.request('rerun-scheduled-execution', {'execution_id': execution_id}, params, options)
class AppSchedulerResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.executions = AppSchedulerExecutionsResource(client)
        self.session_Groups = AppSchedulerSessionGroupsResource(client)
        self.tasks = AppSchedulerTasksResource(client)
class AppNativeSessionsTurnsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, session_id: str | int, params: models.AppNativeSessionsTurnsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppNativeSessionsTurnsListResponse]:
        return self._client.request('list-turns', {'session_id': session_id}, params, options)
    def iterate(self, session_id: str | int, params: models.AppNativeSessionsTurnsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('list-turns', {'session_id': session_id}, params, options)
    def retrieve(self, session_id: str | int, turn_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppNativeSessionsTurnsRetrieveResponse]:
        return self._client.request('get-turn', {'session_id': session_id, 'turn_id': turn_id}, None, options)
class AppNativeSessionsQuestionsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def respond(self, session_id: str | int, params: models.AppNativeSessionsQuestionsRespondParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppNativeSessionsQuestionsRespondResponse]:
        return self._client.request('answer-question', {'session_id': session_id}, params, options)
class AppNativeSessionsPromptQueueResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, session_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppNativeSessionsPromptQueueListResponse]:
        return self._client.request('list-prompt-queue', {'session_id': session_id}, None, options)
    def update(self, session_id: str | int, prompt_id: str | int, params: models.AppNativeSessionsPromptQueueUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppNativeSessionsPromptQueueUpdateResponse]:
        return self._client.request('edit-queued-prompt', {'session_id': session_id, 'prompt_id': prompt_id}, params, options)
    def delete(self, session_id: str | int, prompt_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppNativeSessionsPromptQueueDeleteResponse]:
        return self._client.request('remove-queued-prompt', {'session_id': session_id, 'prompt_id': prompt_id}, None, options)
class AppNativeSessionsPromptsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, session_id: str | int, params: models.AppNativeSessionsPromptsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppNativeSessionsPromptsCreateResponse]:
        return self._client.request('send-prompt', {'session_id': session_id}, params, options)
class AppNativeSessionsOutputResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, session_id: str | int, params: models.AppNativeSessionsOutputRetrieveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppNativeSessionsOutputRetrieveResponse]:
        return self._client.request('get-session-output', {'session_id': session_id}, params, options)
class AppNativeSessionsFeedbackLogsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, session_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppNativeSessionsFeedbackLogsCreateResponse]:
        return self._client.request('collect-feedback-logs', {'session_id': session_id}, None, options)
class AppNativeSessionsEventsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, session_id: str | int, params: models.AppNativeSessionsEventsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppNativeSessionsEventsListResponse]:
        return self._client.request('list-events', {'session_id': session_id}, params, options)
    def iterate(self, session_id: str | int, params: models.AppNativeSessionsEventsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('list-events', {'session_id': session_id}, params, options)
    def stream(self, session_id: str | int, params: models.AppNativeSessionsEventsStreamParams | None = None, *, options: RequestOptions | None = None) -> EventStream:
        return self._client.request('stream-events', {'session_id': session_id}, params, options)
class AppNativeSessionsChildrenResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, session_id: str | int, params: models.AppNativeSessionsChildrenListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppNativeSessionsChildrenListResponse]:
        return self._client.request('list-child-sessions', {'session_id': session_id}, params, options)
    def iterate(self, session_id: str | int, params: models.AppNativeSessionsChildrenListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('list-child-sessions', {'session_id': session_id}, params, options)
class AppNativeSessionsVoiceInputResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def polish(self, params: models.AppNativeSessionsVoiceInputPolishParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppNativeSessionsVoiceInputPolishResponse]:
        return self._client.request('polish-voice-input', {}, params, options)
class AppNativeSessionsModesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AppNativeSessionsModesListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppNativeSessionsModesListResponse]:
        return self._client.request('list-modes', {}, params, options)
class AppNativeSessionsSandboxesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, sandbox_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppNativeSessionsSandboxesRetrieveResponse]:
        return self._client.request('get-sandbox-info', {'sandbox_id': sandbox_id}, None, options)
class AppNativeSessionsRecentResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AppNativeSessionsRecentListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppNativeSessionsRecentListResponse]:
        return self._client.request('list-recent-sessions', {}, params, options)
    def iterate(self, params: models.AppNativeSessionsRecentListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('list-recent-sessions', {}, params, options)
class AppNativeSessionsPinnedResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AppNativeSessionsPinnedListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppNativeSessionsPinnedListResponse]:
        return self._client.request('list-pinned-sessions', {}, params, options)
    def iterate(self, params: models.AppNativeSessionsPinnedListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('list-pinned-sessions', {}, params, options)
class AppNativeSessionsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.pinned = AppNativeSessionsPinnedResource(client)
        self.recent = AppNativeSessionsRecentResource(client)
        self.sandboxes = AppNativeSessionsSandboxesResource(client)
        self.modes = AppNativeSessionsModesResource(client)
        self.voice_Input = AppNativeSessionsVoiceInputResource(client)
        self.children = AppNativeSessionsChildrenResource(client)
        self.events = AppNativeSessionsEventsResource(client)
        self.feedback_Logs = AppNativeSessionsFeedbackLogsResource(client)
        self.output = AppNativeSessionsOutputResource(client)
        self.prompts = AppNativeSessionsPromptsResource(client)
        self.prompt_Queue = AppNativeSessionsPromptQueueResource(client)
        self.questions = AppNativeSessionsQuestionsResource(client)
        self.turns = AppNativeSessionsTurnsResource(client)
    def list(self, params: models.AppNativeSessionsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppNativeSessionsListResponse]:
        return self._client.request('list-sessions', {}, params, options)
    def iterate(self, params: models.AppNativeSessionsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('list-sessions', {}, params, options)
    def create(self, params: models.AppNativeSessionsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppNativeSessionsCreateResponse]:
        return self._client.request('create-session', {}, params, options)
    def retrieve(self, session_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppNativeSessionsRetrieveResponse]:
        return self._client.request('get-session', {'session_id': session_id}, None, options)
    def update(self, session_id: str | int, params: models.AppNativeSessionsUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppNativeSessionsUpdateResponse]:
        return self._client.request('rename-session', {'session_id': session_id}, params, options)
    def delete(self, session_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppNativeSessionsDeleteResponse]:
        return self._client.request('delete-session', {'session_id': session_id}, None, options)
    def cancel(self, session_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppNativeSessionsCancelResponse]:
        return self._client.request('cancel-turn', {'session_id': session_id}, None, options)
    def pin(self, session_id: str | int, params: models.AppNativeSessionsPinParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppNativeSessionsPinResponse]:
        return self._client.request('pin-session', {'session_id': session_id}, params, options)
class AppNativeResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.sessions = AppNativeSessionsResource(client)
class AppResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.native = AppNativeResource(client)
        self.scheduler = AppSchedulerResource(client)
        self.ai_Assets = AppAiAssetsResource(client)
        self.billings = AppBillingsResource(client)
        self.quota = AppQuotaResource(client)
        self.drive = AppDriveResource(client)
        self.feedback = AppFeedbackResource(client)
        self.agents = AppAgentsResource(client)
        self.sessions = AppSessionsResource(client)
class AdminManagedAgentReleaseRequestsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AdminManagedAgentReleaseRequestsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedAgentReleaseRequestsListResponse]:
        return self._client.request('openAPIListManagedAgentReleaseRequests', {}, params, options)
    def iterate(self, params: models.AdminManagedAgentReleaseRequestsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListManagedAgentReleaseRequests', {}, params, options)
class AdminUsersStatusResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def update(self, user_Id: str | int, params: models.AdminUsersStatusUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminUsersStatusUpdateResponse]:
        return self._client.request('openAPIUpdateUserStatus', {'userId': user_Id}, params, options)
class AdminUsersSeatResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def update(self, user_Id: str | int, params: models.AdminUsersSeatUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminUsersSeatUpdateResponse]:
        return self._client.request('openAPIUpdateUserSeat', {'userId': user_Id}, params, options)
class AdminUsersResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.seat = AdminUsersSeatResource(client)
        self.status = AdminUsersStatusResource(client)
    def list(self, params: models.AdminUsersListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminUsersListResponse]:
        return self._client.request('openAPIListUsers', {}, params, options)
    def iterate(self, params: models.AdminUsersListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListUsers', {}, params, options)
    def create(self, params: models.AdminUsersCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminUsersCreateResponse]:
        return self._client.request('openAPICreateUser', {}, params, options)
    def update(self, user_Id: str | int, params: models.AdminUsersUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminUsersUpdateResponse]:
        return self._client.request('openAPIUpdateUser', {'userId': user_Id}, params, options)
    def delete(self, user_Id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminUsersDeleteResponse]:
        return self._client.request('openAPIDeleteUser', {'userId': user_Id}, None, options)
    def activate(self, user_Id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminUsersActivateResponse]:
        return self._client.request('openAPIActivateUser', {'userId': user_Id}, None, options)
class AdminUserLogsExportResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, params: models.AdminUserLogsExportRetrieveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminUserLogsExportRetrieveResponse]:
        return self._client.request('openAPIExportUserLogs', {}, params, options)
class AdminUserLogsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.export = AdminUserLogsExportResource(client)
    def list(self, params: models.AdminUserLogsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminUserLogsListResponse]:
        return self._client.request('openAPIListUserLogs', {}, params, options)
    def iterate(self, params: models.AdminUserLogsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListUserLogs', {}, params, options)
    def retrieve(self, event_id: str | int, params: models.AdminUserLogsRetrieveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminUserLogsRetrieveResponse]:
        return self._client.request('openAPIGetUserLog', {'event_id': event_id}, params, options)
class AdminUserGroupsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AdminUserGroupsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminUserGroupsListResponse]:
        return self._client.request('openAPIListUserGroups', {}, params, options)
    def iterate(self, params: models.AdminUserGroupsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListUserGroups', {}, params, options)
    def create(self, params: models.AdminUserGroupsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminUserGroupsCreateResponse]:
        return self._client.request('openAPICreateUserGroup', {}, params, options)
    def update(self, group_Id: str | int, params: models.AdminUserGroupsUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminUserGroupsUpdateResponse]:
        return self._client.request('openAPIUpdateUserGroup', {'groupId': group_Id}, params, options)
    def delete(self, group_Id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminUserGroupsDeleteResponse]:
        return self._client.request('openAPIDeleteUserGroup', {'groupId': group_Id}, None, options)
class AdminTrustedDevicesTrustedStateResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def update(self, id: str | int, params: models.AdminTrustedDevicesTrustedStateUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminTrustedDevicesTrustedStateUpdateResponse]:
        return self._client.request('openAPISetTrustedDeviceState', {'id': id}, params, options)
class AdminTrustedDevicesImportsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, params: models.AdminTrustedDevicesImportsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminTrustedDevicesImportsCreateResponse]:
        return self._client.request('openAPIImportTrustedDevices', {}, params, options)
class AdminTrustedDevicesImportTemplateResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, params: models.AdminTrustedDevicesImportTemplateRetrieveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminTrustedDevicesImportTemplateRetrieveResponse]:
        return self._client.request('openAPIDownloadTrustedDeviceImportTemplate', {}, params, options)
class AdminTrustedDevicesExportResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, params: models.AdminTrustedDevicesExportRetrieveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminTrustedDevicesExportRetrieveResponse]:
        return self._client.request('openAPIExportTrustedDevices', {}, params, options)
class AdminTrustedDevicesBatchDeletionsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, params: models.AdminTrustedDevicesBatchDeletionsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminTrustedDevicesBatchDeletionsCreateResponse]:
        return self._client.request('openAPIBatchDeleteTrustedDevices', {}, params, options)
class AdminTrustedDevicesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.batch_Deletions = AdminTrustedDevicesBatchDeletionsResource(client)
        self.export = AdminTrustedDevicesExportResource(client)
        self.import_Template = AdminTrustedDevicesImportTemplateResource(client)
        self.imports = AdminTrustedDevicesImportsResource(client)
        self.trusted_State = AdminTrustedDevicesTrustedStateResource(client)
    def list(self, params: models.AdminTrustedDevicesListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminTrustedDevicesListResponse]:
        return self._client.request('openAPIListTrustedDevices', {}, params, options)
    def iterate(self, params: models.AdminTrustedDevicesListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListTrustedDevices', {}, params, options)
    def create(self, params: models.AdminTrustedDevicesCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminTrustedDevicesCreateResponse]:
        return self._client.request('openAPICreateTrustedDevice', {}, params, options)
    def delete(self, id: str | int, params: models.AdminTrustedDevicesDeleteParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminTrustedDevicesDeleteResponse]:
        return self._client.request('openAPIDeleteTrustedDevice', {'id': id}, params, options)
class AdminTrustedDeviceRequestsTrustedDevicesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminTrustedDeviceRequestsTrustedDevicesListResponse]:
        return self._client.request('openAPIListTrustRequestDevices', {'id': id}, None, options)
class AdminTrustedDeviceRequestsReviewsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, params: models.AdminTrustedDeviceRequestsReviewsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminTrustedDeviceRequestsReviewsCreateResponse]:
        return self._client.request('openAPIReviewTrustRequests', {}, params, options)
class AdminTrustedDeviceRequestsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.reviews = AdminTrustedDeviceRequestsReviewsResource(client)
        self.trusted_Devices = AdminTrustedDeviceRequestsTrustedDevicesResource(client)
    def list(self, params: models.AdminTrustedDeviceRequestsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminTrustedDeviceRequestsListResponse]:
        return self._client.request('openAPIListTrustRequests', {}, params, options)
    def inspections(self, id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminTrustedDeviceRequestsInspectionsResponse]:
        return self._client.request('openAPIInspectTrustRequest', {'id': id}, None, options)
class AdminTrustedDevicePoliciesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AdminTrustedDevicePoliciesListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminTrustedDevicePoliciesListResponse]:
        return self._client.request('openAPIListTrustedDevicePolicies', {}, params, options)
    def iterate(self, params: models.AdminTrustedDevicePoliciesListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListTrustedDevicePolicies', {}, params, options)
    def create(self, params: models.AdminTrustedDevicePoliciesCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminTrustedDevicePoliciesCreateResponse]:
        return self._client.request('openAPICreateTrustedDevicePolicy', {}, params, options)
    def evaluations(self, params: models.AdminTrustedDevicePoliciesEvaluationsParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminTrustedDevicePoliciesEvaluationsResponse]:
        return self._client.request('openAPIEvaluateTrustedDevicePolicy', {}, params, options)
    def update(self, policy_Id: str | int, params: models.AdminTrustedDevicePoliciesUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminTrustedDevicePoliciesUpdateResponse]:
        return self._client.request('openAPIUpdateTrustedDevicePolicy', {'policyId': policy_Id}, params, options)
    def delete(self, policy_Id: str | int, params: models.AdminTrustedDevicePoliciesDeleteParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminTrustedDevicePoliciesDeleteResponse]:
        return self._client.request('openAPIDeleteTrustedDevicePolicy', {'policyId': policy_Id}, params, options)
class AdminSkillsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AdminSkillsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminSkillsListResponse]:
        return self._client.request('openAPIListSkills', {}, params, options)
    def iterate(self, params: models.AdminSkillsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListSkills', {}, params, options)
    def create(self, params: models.AdminSkillsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminSkillsCreateResponse]:
        return self._client.request('openAPICreateSkill', {}, params, options)
    def update(self, resource_Id: str | int, params: models.AdminSkillsUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminSkillsUpdateResponse]:
        return self._client.request('openAPIUpdateSkill', {'resourceId': resource_Id}, params, options)
    def delete(self, resource_Id: str | int, params: models.AdminSkillsDeleteParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminSkillsDeleteResponse]:
        return self._client.request('openAPIDeleteSkill', {'resourceId': resource_Id}, params, options)
class AdminSkillUploadReviewsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AdminSkillUploadReviewsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminSkillUploadReviewsListResponse]:
        return self._client.request('openAPIListSkillUploadReviews', {}, params, options)
    def iterate(self, params: models.AdminSkillUploadReviewsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListSkillUploadReviews', {}, params, options)
    def decision(self, review_Id: str | int, params: models.AdminSkillUploadReviewsDecisionParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminSkillUploadReviewsDecisionResponse]:
        return self._client.request('openAPIDecideSkillUploadReview', {'reviewId': review_Id}, params, options)
class AdminSkillPoliciesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AdminSkillPoliciesListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminSkillPoliciesListResponse]:
        return self._client.request('openAPIListSkillPolicies', {}, params, options)
    def iterate(self, params: models.AdminSkillPoliciesListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListSkillPolicies', {}, params, options)
    def create(self, params: models.AdminSkillPoliciesCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminSkillPoliciesCreateResponse]:
        return self._client.request('openAPICreateSkillPolicy', {}, params, options)
    def update(self, policy_Id: str | int, params: models.AdminSkillPoliciesUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminSkillPoliciesUpdateResponse]:
        return self._client.request('openAPIUpdateSkillPolicy', {'policyId': policy_Id}, params, options)
    def delete(self, policy_Id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminSkillPoliciesDeleteResponse]:
        return self._client.request('openAPIDeleteSkillPolicy', {'policyId': policy_Id}, None, options)
class AdminSkillCategoriesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AdminSkillCategoriesListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminSkillCategoriesListResponse]:
        return self._client.request('openAPIListSkillCategories', {}, params, options)
    def iterate(self, params: models.AdminSkillCategoriesListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListSkillCategories', {}, params, options)
    def create(self, params: models.AdminSkillCategoriesCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminSkillCategoriesCreateResponse]:
        return self._client.request('openAPICreateSkillCategory', {}, params, options)
    def update(self, category_Id: str | int, params: models.AdminSkillCategoriesUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminSkillCategoriesUpdateResponse]:
        return self._client.request('openAPIUpdateSkillCategory', {'categoryId': category_Id}, params, options)
    def delete(self, category_Id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminSkillCategoriesDeleteResponse]:
        return self._client.request('openAPIDeleteSkillCategory', {'categoryId': category_Id}, None, options)
class AdminSensitiveWordLibrariesTestResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, params: models.AdminSensitiveWordLibrariesTestCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminSensitiveWordLibrariesTestCreateResponse]:
        return self._client.request('openAPITestSensitiveWords', {}, params, options)
class AdminSensitiveWordLibrariesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.test = AdminSensitiveWordLibrariesTestResource(client)
    def list(self, params: models.AdminSensitiveWordLibrariesListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminSensitiveWordLibrariesListResponse]:
        return self._client.request('openAPIListSensitiveWordLibraries', {}, params, options)
    def iterate(self, params: models.AdminSensitiveWordLibrariesListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListSensitiveWordLibraries', {}, params, options)
    def create(self, params: models.AdminSensitiveWordLibrariesCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminSensitiveWordLibrariesCreateResponse]:
        return self._client.request('openAPICreateSensitiveWordLibrary', {}, params, options)
    def update(self, library_Id: str | int, params: models.AdminSensitiveWordLibrariesUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminSensitiveWordLibrariesUpdateResponse]:
        return self._client.request('openAPIUpdateSensitiveWordLibrary', {'libraryId': library_Id}, params, options)
    def delete(self, library_Id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminSensitiveWordLibrariesDeleteResponse]:
        return self._client.request('openAPIDeleteSensitiveWordLibrary', {'libraryId': library_Id}, None, options)
class AdminSeatsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, *, options: RequestOptions | None = None) -> Response[models.AdminSeatsListResponse]:
        return self._client.request('openAPIListSeats', {}, None, options)
class AdminSeatRequestsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AdminSeatRequestsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminSeatRequestsListResponse]:
        return self._client.request('openAPIListSeatRequests', {}, params, options)
    def iterate(self, params: models.AdminSeatRequestsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListSeatRequests', {}, params, options)
    def decision(self, request_Id: str | int, params: models.AdminSeatRequestsDecisionParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminSeatRequestsDecisionResponse]:
        return self._client.request('openAPIDecideSeatRequest', {'requestId': request_Id}, params, options)
class AdminResourceUploadsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, params: models.AdminResourceUploadsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminResourceUploadsCreateResponse]:
        return self._client.request('openAPICreateResourceUpload', {}, params, options)
    def retrieve(self, upload_Id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminResourceUploadsRetrieveResponse]:
        return self._client.request('openAPIGetResourceUpload', {'uploadId': upload_Id}, None, options)
    def complete(self, upload_Id: str | int, params: models.AdminResourceUploadsCompleteParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminResourceUploadsCompleteResponse]:
        return self._client.request('openAPICompleteResourceUpload', {'uploadId': upload_Id}, params, options)
class AdminResolvedUserQuotaQueriesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, params: models.AdminResolvedUserQuotaQueriesCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminResolvedUserQuotaQueriesCreateResponse]:
        return self._client.request('openAPIBatchUserQuotas', {}, params, options)
class AdminQuotaPoliciesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AdminQuotaPoliciesListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminQuotaPoliciesListResponse]:
        return self._client.request('openAPIListQuotaPolicies', {}, params, options)
    def iterate(self, params: models.AdminQuotaPoliciesListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListQuotaPolicies', {}, params, options)
    def create(self, params: models.AdminQuotaPoliciesCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminQuotaPoliciesCreateResponse]:
        return self._client.request('openAPICreateQuotaPolicy', {}, params, options)
    def update(self, policy_Id: str | int, params: models.AdminQuotaPoliciesUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminQuotaPoliciesUpdateResponse]:
        return self._client.request('openAPIUpdateQuotaPolicy', {'policyId': policy_Id}, params, options)
    def delete(self, policy_Id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminQuotaPoliciesDeleteResponse]:
        return self._client.request('openAPIDeleteQuotaPolicy', {'policyId': policy_Id}, None, options)
class AdminQuotaBalanceResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, *, options: RequestOptions | None = None) -> Response[models.AdminQuotaBalanceRetrieveResponse]:
        return self._client.request('openAPIGetQuotaBalance', {}, None, options)
class AdminPolicyDeliveryConfigsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AdminPolicyDeliveryConfigsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminPolicyDeliveryConfigsListResponse]:
        return self._client.request('openAPIListPolicyDeliveryConfigs', {}, params, options)
    def update(self, policy_id: str | int, params: models.AdminPolicyDeliveryConfigsUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminPolicyDeliveryConfigsUpdateResponse]:
        return self._client.request('openAPIPutPolicyDeliveryConfig', {'policy_id': policy_id}, params, options)
class AdminPersonalizationPolicyGroupsWebPluginBundleUploadSessionsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, group_id: str | int, params: models.AdminPersonalizationPolicyGroupsWebPluginBundleUploadSessionsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminPersonalizationPolicyGroupsWebPluginBundleUploadSessionsCreateResponse]:
        return self._client.request('openAPICreatePolicyWebPluginBundleUploadSession', {'group_id': group_id}, params, options)
class AdminPersonalizationPolicyGroupsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.web_Plugin_Bundle_Upload_Sessions = AdminPersonalizationPolicyGroupsWebPluginBundleUploadSessionsResource(client)
    def list(self, *, options: RequestOptions | None = None) -> Response[models.AdminPersonalizationPolicyGroupsListResponse]:
        return self._client.request('openAPIListPersonalizationPolicyGroups', {}, None, options)
    def create(self, params: models.AdminPersonalizationPolicyGroupsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminPersonalizationPolicyGroupsCreateResponse]:
        return self._client.request('openAPICreatePersonalizationPolicyGroup', {}, params, options)
    def retrieve(self, group_id: str | int, params: models.AdminPersonalizationPolicyGroupsRetrieveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminPersonalizationPolicyGroupsRetrieveResponse]:
        return self._client.request('openAPIGetPersonalizationPolicyGroup', {'group_id': group_id}, params, options)
    def update(self, group_id: str | int, params: models.AdminPersonalizationPolicyGroupsUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminPersonalizationPolicyGroupsUpdateResponse]:
        return self._client.request('openAPIUpdatePersonalizationPolicyGroup', {'group_id': group_id}, params, options)
    def delete(self, group_id: str | int, params: models.AdminPersonalizationPolicyGroupsDeleteParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminPersonalizationPolicyGroupsDeleteResponse]:
        return self._client.request('openAPIDeletePersonalizationPolicyGroup', {'group_id': group_id}, params, options)
class AdminPersonalizationPolicyGroupMatchesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, params: models.AdminPersonalizationPolicyGroupMatchesRetrieveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminPersonalizationPolicyGroupMatchesRetrieveResponse]:
        return self._client.request('openAPIMatchPersonalizationPolicyGroup', {}, params, options)
class AdminPersonalizationLoginBackgroundUploadSessionsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, params: models.AdminPersonalizationLoginBackgroundUploadSessionsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminPersonalizationLoginBackgroundUploadSessionsCreateResponse]:
        return self._client.request('openAPICreateLoginBackgroundUploadSession', {}, params, options)
class AdminPersonalizationConfigsLoginResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, *, options: RequestOptions | None = None) -> Response[models.AdminPersonalizationConfigsLoginRetrieveResponse]:
        return self._client.request('openAPIGetPersonalizationLogin', {}, None, options)
    def publications(self, params: models.AdminPersonalizationConfigsLoginPublicationsParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminPersonalizationConfigsLoginPublicationsResponse]:
        return self._client.request('openAPIPublishPersonalizationLogin', {}, params, options)
class AdminPersonalizationConfigsInputPlaceholderResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, *, options: RequestOptions | None = None) -> Response[models.AdminPersonalizationConfigsInputPlaceholderRetrieveResponse]:
        return self._client.request('openAPIGetPersonalizationInputPlaceholder', {}, None, options)
    def publications(self, params: models.AdminPersonalizationConfigsInputPlaceholderPublicationsParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminPersonalizationConfigsInputPlaceholderPublicationsResponse]:
        return self._client.request('openAPIPublishPersonalizationInputPlaceholder', {}, params, options)
class AdminPersonalizationConfigsHomepageResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, *, options: RequestOptions | None = None) -> Response[models.AdminPersonalizationConfigsHomepageRetrieveResponse]:
        return self._client.request('openAPIGetPersonalizationHomepage', {}, None, options)
    def publications(self, params: models.AdminPersonalizationConfigsHomepagePublicationsParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminPersonalizationConfigsHomepagePublicationsResponse]:
        return self._client.request('openAPIPublishPersonalizationHomepage', {}, params, options)
class AdminPersonalizationConfigsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.homepage = AdminPersonalizationConfigsHomepageResource(client)
        self.input_Placeholder = AdminPersonalizationConfigsInputPlaceholderResource(client)
        self.login = AdminPersonalizationConfigsLoginResource(client)
class AdminPersonalizationResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.configs = AdminPersonalizationConfigsResource(client)
        self.login_Background_Upload_Sessions = AdminPersonalizationLoginBackgroundUploadSessionsResource(client)
        self.policy_Group_Matches = AdminPersonalizationPolicyGroupMatchesResource(client)
        self.policy_Groups = AdminPersonalizationPolicyGroupsResource(client)
class AdminOrganizationAccessDomainResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, *, options: RequestOptions | None = None) -> Response[models.AdminOrganizationAccessDomainRetrieveResponse]:
        return self._client.request('openAPIGetOrganizationAccessDomain', {}, None, options)
class AdminOrganizationResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.access_Domain = AdminOrganizationAccessDomainResource(client)
    def retrieve(self, *, options: RequestOptions | None = None) -> Response[models.AdminOrganizationRetrieveResponse]:
        return self._client.request('openAPIGetOrganization', {}, None, options)
    def update(self, params: models.AdminOrganizationUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminOrganizationUpdateResponse]:
        return self._client.request('openAPIUpdateOrganization', {}, params, options)
class AdminOpenPlatformAppsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, *, options: RequestOptions | None = None) -> Response[models.AdminOpenPlatformAppsListResponse]:
        return self._client.request('openAPIListOpenPlatformApps', {}, None, options)
class AdminOpenPlatformResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.apps = AdminOpenPlatformAppsResource(client)
class AdminNetworkRangesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, *, options: RequestOptions | None = None) -> Response[models.AdminNetworkRangesRetrieveResponse]:
        return self._client.request('openAPIGetNetworkRanges', {}, None, options)
    def update(self, params: models.AdminNetworkRangesUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminNetworkRangesUpdateResponse]:
        return self._client.request('openAPIReplaceNetworkRanges', {}, params, options)
class AdminModelsSystemResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, *, options: RequestOptions | None = None) -> Response[models.AdminModelsSystemListResponse]:
        return self._client.request('openAPIListSystemModels', {}, None, options)
class AdminModelsCustomResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AdminModelsCustomListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminModelsCustomListResponse]:
        return self._client.request('openAPIListCustomModels', {}, params, options)
    def iterate(self, params: models.AdminModelsCustomListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListCustomModels', {}, params, options)
    def create(self, params: models.AdminModelsCustomCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminModelsCustomCreateResponse]:
        return self._client.request('openAPICreateCustomModel', {}, params, options)
    def retrieve(self, id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminModelsCustomRetrieveResponse]:
        return self._client.request('openAPIGetCustomModel', {'id': id}, None, options)
    def update(self, id: str | int, params: models.AdminModelsCustomUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminModelsCustomUpdateResponse]:
        return self._client.request('openAPIUpdateCustomModel', {'id': id}, params, options)
    def delete(self, id: str | int, params: models.AdminModelsCustomDeleteParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminModelsCustomDeleteResponse]:
        return self._client.request('openAPIDeleteCustomModel', {'id': id}, params, options)
    def activate(self, id: str | int, params: models.AdminModelsCustomActivateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminModelsCustomActivateResponse]:
        return self._client.request('openAPIActivateCustomModel', {'id': id}, params, options)
    def disable(self, id: str | int, params: models.AdminModelsCustomDisableParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminModelsCustomDisableResponse]:
        return self._client.request('openAPIDisableCustomModel', {'id': id}, params, options)
class AdminModelsConnectionTestsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, params: models.AdminModelsConnectionTestsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminModelsConnectionTestsCreateResponse]:
        return self._client.request('openAPITestModelConnection', {}, params, options)
class AdminModelsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.connection_Tests = AdminModelsConnectionTestsResource(client)
        self.custom = AdminModelsCustomResource(client)
        self.system = AdminModelsSystemResource(client)
class AdminModelPoliciesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AdminModelPoliciesListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminModelPoliciesListResponse]:
        return self._client.request('openAPIListModelPolicies', {}, params, options)
    def iterate(self, params: models.AdminModelPoliciesListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListModelPolicies', {}, params, options)
    def create(self, params: models.AdminModelPoliciesCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminModelPoliciesCreateResponse]:
        return self._client.request('openAPICreateModelPolicy', {}, params, options)
    def update(self, policy_Id: str | int, params: models.AdminModelPoliciesUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminModelPoliciesUpdateResponse]:
        return self._client.request('openAPIUpdateModelPolicy', {'policyId': policy_Id}, params, options)
    def delete(self, policy_Id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminModelPoliciesDeleteResponse]:
        return self._client.request('openAPIDeleteModelPolicy', {'policyId': policy_Id}, None, options)
class AdminMeteringPolicyResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, *, options: RequestOptions | None = None) -> Response[models.AdminMeteringPolicyRetrieveResponse]:
        return self._client.request('openAPIGetMeteringPolicy', {}, None, options)
class AdminManagedAgentsRollbackRequestsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, id: str | int, params: models.AdminManagedAgentsRollbackRequestsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedAgentsRollbackRequestsCreateResponse]:
        return self._client.request('openAPIRequestManagedAgentRollback', {'id': id}, params, options)
class AdminManagedAgentsReleaseRequestsDecisionsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, id: str | int, request_id: str | int, params: models.AdminManagedAgentsReleaseRequestsDecisionsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedAgentsReleaseRequestsDecisionsCreateResponse]:
        return self._client.request('openAPIReviewManagedAgentRelease', {'id': id, 'request_id': request_id}, params, options)
class AdminManagedAgentsReleaseRequestsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.decisions = AdminManagedAgentsReleaseRequestsDecisionsResource(client)
class AdminManagedAgentsOfflineRequestsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, id: str | int, params: models.AdminManagedAgentsOfflineRequestsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedAgentsOfflineRequestsCreateResponse]:
        return self._client.request('openAPIRequestManagedAgentOffline', {'id': id}, params, options)
class AdminManagedAgentsVersionsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, id: str | int, params: models.AdminManagedAgentsVersionsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedAgentsVersionsListResponse]:
        return self._client.request('openAPIListManagedAgentVersions', {'id': id}, params, options)
    def iterate(self, id: str | int, params: models.AdminManagedAgentsVersionsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListManagedAgentVersions', {'id': id}, params, options)
class AdminManagedAgentsOptionsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, *, options: RequestOptions | None = None) -> Response[models.AdminManagedAgentsOptionsListResponse]:
        return self._client.request('openAPIListManagedAgentOptions', {}, None, options)
class AdminManagedAgentsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.options = AdminManagedAgentsOptionsResource(client)
        self.versions = AdminManagedAgentsVersionsResource(client)
        self.offline_Requests = AdminManagedAgentsOfflineRequestsResource(client)
        self.release_Requests = AdminManagedAgentsReleaseRequestsResource(client)
        self.rollback_Requests = AdminManagedAgentsRollbackRequestsResource(client)
    def list(self, params: models.AdminManagedAgentsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedAgentsListResponse]:
        return self._client.request('openAPIListManagedAgents', {}, params, options)
    def iterate(self, params: models.AdminManagedAgentsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListManagedAgents', {}, params, options)
    def create(self, params: models.AdminManagedAgentsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedAgentsCreateResponse]:
        return self._client.request('openAPICreateManagedAgent', {}, params, options)
    def retrieve(self, id: str | int, params: models.AdminManagedAgentsRetrieveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedAgentsRetrieveResponse]:
        return self._client.request('openAPIGetManagedAgent', {'id': id}, params, options)
    def update(self, id: str | int, params: models.AdminManagedAgentsUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedAgentsUpdateResponse]:
        return self._client.request('openAPIUpdateManagedAgent', {'id': id}, params, options)
    def archive(self, id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminManagedAgentsArchiveResponse]:
        return self._client.request('openAPIArchiveManagedAgent', {'id': id}, None, options)
class AdminManagedAgentPoliciesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AdminManagedAgentPoliciesListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedAgentPoliciesListResponse]:
        return self._client.request('openAPIListManagedAgentPolicies', {}, params, options)
    def iterate(self, params: models.AdminManagedAgentPoliciesListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListManagedAgentPolicies', {}, params, options)
    def create(self, params: models.AdminManagedAgentPoliciesCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedAgentPoliciesCreateResponse]:
        return self._client.request('openAPICreateManagedAgentPolicy', {}, params, options)
    def update(self, policy_Id: str | int, params: models.AdminManagedAgentPoliciesUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedAgentPoliciesUpdateResponse]:
        return self._client.request('openAPIUpdateManagedAgentPolicy', {'policyId': policy_Id}, params, options)
    def delete(self, policy_Id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminManagedAgentPoliciesDeleteResponse]:
        return self._client.request('openAPIDeleteManagedAgentPolicy', {'policyId': policy_Id}, None, options)
class AdminMailTestsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, params: models.AdminMailTestsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminMailTestsCreateResponse]:
        return self._client.request('openAPICreateMailTest', {}, params, options)
class AdminMailTemplatesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AdminMailTemplatesListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminMailTemplatesListResponse]:
        return self._client.request('openAPIListMailTemplates', {}, params, options)
    def iterate(self, params: models.AdminMailTemplatesListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListMailTemplates', {}, params, options)
    def update(self, template_id: str | int, params: models.AdminMailTemplatesUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminMailTemplatesUpdateResponse]:
        return self._client.request('openAPIUpdateMailTemplate', {'template_id': template_id}, params, options)
    def preview(self, template_id: str | int, params: models.AdminMailTemplatesPreviewParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminMailTemplatesPreviewResponse]:
        return self._client.request('openAPIPreviewMailTemplate', {'template_id': template_id}, params, options)
class AdminMailServersCurrentActivationResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def update(self, params: models.AdminMailServersCurrentActivationUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminMailServersCurrentActivationUpdateResponse]:
        return self._client.request('openAPISetMailServerActivation', {}, params, options)
class AdminMailServersCurrentResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.activation = AdminMailServersCurrentActivationResource(client)
    def retrieve(self, *, options: RequestOptions | None = None) -> Response[models.AdminMailServersCurrentRetrieveResponse]:
        return self._client.request('openAPIGetMailServer', {}, None, options)
    def update(self, params: models.AdminMailServersCurrentUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminMailServersCurrentUpdateResponse]:
        return self._client.request('openAPIUpdateMailServer', {}, params, options)
class AdminMailServersResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.current = AdminMailServersCurrentResource(client)
class AdminJoinRequestsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AdminJoinRequestsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminJoinRequestsListResponse]:
        return self._client.request('openAPIListJoinRequests', {}, params, options)
    def iterate(self, params: models.AdminJoinRequestsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListJoinRequests', {}, params, options)
    def decision(self, request_Id: str | int, params: models.AdminJoinRequestsDecisionParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminJoinRequestsDecisionResponse]:
        return self._client.request('openAPIDecideJoinRequest', {'requestId': request_Id}, params, options)
class AdminIndividualQuotaConfigsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AdminIndividualQuotaConfigsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminIndividualQuotaConfigsListResponse]:
        return self._client.request('openAPIListIndividualQuotas', {}, params, options)
    def iterate(self, params: models.AdminIndividualQuotaConfigsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListIndividualQuotas', {}, params, options)
    def create(self, params: models.AdminIndividualQuotaConfigsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminIndividualQuotaConfigsCreateResponse]:
        return self._client.request('openAPICreateIndividualQuota', {}, params, options)
    def retrieve(self, user_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminIndividualQuotaConfigsRetrieveResponse]:
        return self._client.request('openAPIGetIndividualQuota', {'user_id': user_id}, None, options)
    def update(self, user_id: str | int, params: models.AdminIndividualQuotaConfigsUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminIndividualQuotaConfigsUpdateResponse]:
        return self._client.request('openAPIUpdateIndividualQuota', {'user_id': user_id}, params, options)
    def delete(self, user_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminIndividualQuotaConfigsDeleteResponse]:
        return self._client.request('openAPIDeleteIndividualQuota', {'user_id': user_id}, None, options)
class AdminImChannelsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AdminImChannelsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminImChannelsListResponse]:
        return self._client.request('openAPIListIMChannels', {}, params, options)
    def iterate(self, params: models.AdminImChannelsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListIMChannels', {}, params, options)
    def update(self, channel_Id: str | int, params: models.AdminImChannelsUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminImChannelsUpdateResponse]:
        return self._client.request('openAPIUpdateIMChannel', {'channelId': channel_Id}, params, options)
class AdminHookPoliciesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AdminHookPoliciesListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminHookPoliciesListResponse]:
        return self._client.request('openAPIListHookPolicies', {}, params, options)
    def iterate(self, params: models.AdminHookPoliciesListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListHookPolicies', {}, params, options)
    def create(self, params: models.AdminHookPoliciesCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminHookPoliciesCreateResponse]:
        return self._client.request('openAPICreateHookPolicy', {}, params, options)
    def update(self, policy_Id: str | int, params: models.AdminHookPoliciesUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminHookPoliciesUpdateResponse]:
        return self._client.request('openAPIUpdateHookPolicy', {'policyId': policy_Id}, params, options)
    def delete(self, policy_Id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminHookPoliciesDeleteResponse]:
        return self._client.request('openAPIDeleteHookPolicy', {'policyId': policy_Id}, None, options)
class AdminForceLogoutTasksExecutionUsersExportResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, task_Id: str | int, params: models.AdminForceLogoutTasksExecutionUsersExportRetrieveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminForceLogoutTasksExecutionUsersExportRetrieveResponse]:
        return self._client.request('openAPIExportForceLogoutTaskExecutionUsers', {'taskId': task_Id}, params, options)
class AdminForceLogoutTasksExecutionUsersResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.export = AdminForceLogoutTasksExecutionUsersExportResource(client)
    def list(self, task_Id: str | int, params: models.AdminForceLogoutTasksExecutionUsersListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminForceLogoutTasksExecutionUsersListResponse]:
        return self._client.request('openAPIListForceLogoutTaskExecutionUsers', {'taskId': task_Id}, params, options)
class AdminForceLogoutTasksCancellationsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, task_Id: str | int, params: models.AdminForceLogoutTasksCancellationsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminForceLogoutTasksCancellationsCreateResponse]:
        return self._client.request('openAPICancelForceLogoutTask', {'taskId': task_Id}, params, options)
class AdminForceLogoutTasksResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.cancellations = AdminForceLogoutTasksCancellationsResource(client)
        self.execution_Users = AdminForceLogoutTasksExecutionUsersResource(client)
    def list(self, params: models.AdminForceLogoutTasksListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminForceLogoutTasksListResponse]:
        return self._client.request('openAPIListForceLogoutTasks', {}, params, options)
    def iterate(self, params: models.AdminForceLogoutTasksListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListForceLogoutTasks', {}, params, options)
    def create(self, params: models.AdminForceLogoutTasksCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminForceLogoutTasksCreateResponse]:
        return self._client.request('openAPICreateForceLogoutTask', {}, params, options)
    def retrieve(self, task_Id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminForceLogoutTasksRetrieveResponse]:
        return self._client.request('openAPIGetForceLogoutTask', {'taskId': task_Id}, None, options)
    def update(self, task_Id: str | int, params: models.AdminForceLogoutTasksUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminForceLogoutTasksUpdateResponse]:
        return self._client.request('openAPIUpdateForceLogoutTask', {'taskId': task_Id}, params, options)
class AdminExpertSuitesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AdminExpertSuitesListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminExpertSuitesListResponse]:
        return self._client.request('openAPIListExpertSuites', {}, params, options)
    def iterate(self, params: models.AdminExpertSuitesListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListExpertSuites', {}, params, options)
    def create(self, params: models.AdminExpertSuitesCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminExpertSuitesCreateResponse]:
        return self._client.request('openAPICreateExpertSuite', {}, params, options)
    def update(self, resource_Id: str | int, params: models.AdminExpertSuitesUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminExpertSuitesUpdateResponse]:
        return self._client.request('openAPIUpdateExpertSuite', {'resourceId': resource_Id}, params, options)
    def delete(self, resource_Id: str | int, params: models.AdminExpertSuitesDeleteParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminExpertSuitesDeleteResponse]:
        return self._client.request('openAPIDeleteExpertSuite', {'resourceId': resource_Id}, params, options)
class AdminExpertSuiteUploadReviewsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AdminExpertSuiteUploadReviewsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminExpertSuiteUploadReviewsListResponse]:
        return self._client.request('openAPIListExpertSuiteUploadReviews', {}, params, options)
    def iterate(self, params: models.AdminExpertSuiteUploadReviewsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListExpertSuiteUploadReviews', {}, params, options)
    def decision(self, review_Id: str | int, params: models.AdminExpertSuiteUploadReviewsDecisionParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminExpertSuiteUploadReviewsDecisionResponse]:
        return self._client.request('openAPIDecideExpertSuiteUploadReview', {'reviewId': review_Id}, params, options)
class AdminExpertSuitePoliciesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AdminExpertSuitePoliciesListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminExpertSuitePoliciesListResponse]:
        return self._client.request('openAPIListExpertSuitePolicies', {}, params, options)
    def iterate(self, params: models.AdminExpertSuitePoliciesListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListExpertSuitePolicies', {}, params, options)
    def create(self, params: models.AdminExpertSuitePoliciesCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminExpertSuitePoliciesCreateResponse]:
        return self._client.request('openAPICreateExpertSuitePolicy', {}, params, options)
    def update(self, policy_Id: str | int, params: models.AdminExpertSuitePoliciesUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminExpertSuitePoliciesUpdateResponse]:
        return self._client.request('openAPIUpdateExpertSuitePolicy', {'policyId': policy_Id}, params, options)
    def delete(self, policy_Id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminExpertSuitePoliciesDeleteResponse]:
        return self._client.request('openAPIDeleteExpertSuitePolicy', {'policyId': policy_Id}, None, options)
class AdminExpertSuiteCategoriesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AdminExpertSuiteCategoriesListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminExpertSuiteCategoriesListResponse]:
        return self._client.request('openAPIListExpertSuiteCategories', {}, params, options)
    def iterate(self, params: models.AdminExpertSuiteCategoriesListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListExpertSuiteCategories', {}, params, options)
    def create(self, params: models.AdminExpertSuiteCategoriesCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminExpertSuiteCategoriesCreateResponse]:
        return self._client.request('openAPICreateExpertSuiteCategory', {}, params, options)
    def update(self, category_Id: str | int, params: models.AdminExpertSuiteCategoriesUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminExpertSuiteCategoriesUpdateResponse]:
        return self._client.request('openAPIUpdateExpertSuiteCategory', {'categoryId': category_Id}, params, options)
    def delete(self, category_Id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminExpertSuiteCategoriesDeleteResponse]:
        return self._client.request('openAPIDeleteExpertSuiteCategory', {'categoryId': category_Id}, None, options)
class AdminEnvironmentVariablesSystemEnabledResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def update(self, key: str | int, params: models.AdminEnvironmentVariablesSystemEnabledUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminEnvironmentVariablesSystemEnabledUpdateResponse]:
        return self._client.request('openAPISetEnvironmentSystemEnabled', {'key': key}, params, options)
class AdminEnvironmentVariablesSystemResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.enabled = AdminEnvironmentVariablesSystemEnabledResource(client)
class AdminEnvironmentVariablesCustomEnabledResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def update(self, id: str | int, params: models.AdminEnvironmentVariablesCustomEnabledUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminEnvironmentVariablesCustomEnabledUpdateResponse]:
        return self._client.request('openAPISetEnvironmentCustomEnabled', {'id': id}, params, options)
class AdminEnvironmentVariablesCustomResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.enabled = AdminEnvironmentVariablesCustomEnabledResource(client)
    def create(self, params: models.AdminEnvironmentVariablesCustomCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminEnvironmentVariablesCustomCreateResponse]:
        return self._client.request('openAPICreateEnvironmentCustom', {}, params, options)
    def update(self, id: str | int, params: models.AdminEnvironmentVariablesCustomUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminEnvironmentVariablesCustomUpdateResponse]:
        return self._client.request('openAPIUpdateEnvironmentCustom', {'id': id}, params, options)
    def delete(self, id: str | int, params: models.AdminEnvironmentVariablesCustomDeleteParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminEnvironmentVariablesCustomDeleteResponse]:
        return self._client.request('openAPIDeleteEnvironmentCustom', {'id': id}, params, options)
class AdminEnvironmentVariablesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.custom = AdminEnvironmentVariablesCustomResource(client)
        self.system = AdminEnvironmentVariablesSystemResource(client)
    def list(self, *, options: RequestOptions | None = None) -> Response[models.AdminEnvironmentVariablesListResponse]:
        return self._client.request('openAPIListEnvironmentVariables', {}, None, options)
class AdminEnvironmentPackagesEnabledResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def update(self, id: str | int, params: models.AdminEnvironmentPackagesEnabledUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminEnvironmentPackagesEnabledUpdateResponse]:
        return self._client.request('openAPISetEnvironmentPackageEnabled', {'id': id}, params, options)
class AdminEnvironmentPackagesUploadsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, params: models.AdminEnvironmentPackagesUploadsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminEnvironmentPackagesUploadsCreateResponse]:
        return self._client.request('openAPIUploadEnvironmentPackageFile', {}, params, options)
class AdminEnvironmentPackagesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.uploads = AdminEnvironmentPackagesUploadsResource(client)
        self.enabled = AdminEnvironmentPackagesEnabledResource(client)
    def list(self, params: models.AdminEnvironmentPackagesListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminEnvironmentPackagesListResponse]:
        return self._client.request('openAPIListEnvironmentPackages', {}, params, options)
    def iterate(self, params: models.AdminEnvironmentPackagesListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListEnvironmentPackages', {}, params, options)
    def create(self, params: models.AdminEnvironmentPackagesCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminEnvironmentPackagesCreateResponse]:
        return self._client.request('openAPICreateEnvironmentPackage', {}, params, options)
    def update(self, id: str | int, params: models.AdminEnvironmentPackagesUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminEnvironmentPackagesUpdateResponse]:
        return self._client.request('openAPIReplaceEnvironmentPackage', {'id': id}, params, options)
    def delete(self, id: str | int, params: models.AdminEnvironmentPackagesDeleteParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminEnvironmentPackagesDeleteResponse]:
        return self._client.request('openAPIDeleteEnvironmentPackage', {'id': id}, params, options)
class AdminDirectorySyncSourcesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, *, options: RequestOptions | None = None) -> Response[models.AdminDirectorySyncSourcesListResponse]:
        return self._client.request('openAPIListDirectorySyncSources', {}, None, options)
    def update(self, source_Id: str | int, params: models.AdminDirectorySyncSourcesUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminDirectorySyncSourcesUpdateResponse]:
        return self._client.request('openAPIPutDirectorySyncSource', {'sourceId': source_Id}, params, options)
    def delete(self, source_Id: str | int, params: models.AdminDirectorySyncSourcesDeleteParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminDirectorySyncSourcesDeleteResponse]:
        return self._client.request('openAPIDeleteDirectorySyncSource', {'sourceId': source_Id}, params, options)
class AdminDirectorySyncRunsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, params: models.AdminDirectorySyncRunsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminDirectorySyncRunsCreateResponse]:
        return self._client.request('openAPIRunDirectorySync', {}, params, options)
    def retrieve(self, run_Id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminDirectorySyncRunsRetrieveResponse]:
        return self._client.request('openAPIGetDirectorySyncRun', {'runId': run_Id}, None, options)
class AdminDirectorySyncResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.runs = AdminDirectorySyncRunsResource(client)
        self.sources = AdminDirectorySyncSourcesResource(client)
class AdminDepartmentsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AdminDepartmentsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminDepartmentsListResponse]:
        return self._client.request('openAPIListDepartments', {}, params, options)
    def iterate(self, params: models.AdminDepartmentsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListDepartments', {}, params, options)
    def create(self, params: models.AdminDepartmentsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminDepartmentsCreateResponse]:
        return self._client.request('openAPICreateDepartment', {}, params, options)
    def update(self, department_Id: str | int, params: models.AdminDepartmentsUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminDepartmentsUpdateResponse]:
        return self._client.request('openAPIUpdateDepartment', {'departmentId': department_Id}, params, options)
    def delete(self, department_Id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminDepartmentsDeleteResponse]:
        return self._client.request('openAPIDeleteDepartment', {'departmentId': department_Id}, None, options)
class AdminConnectorsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AdminConnectorsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminConnectorsListResponse]:
        return self._client.request('openAPIListConnectors', {}, params, options)
    def iterate(self, params: models.AdminConnectorsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListConnectors', {}, params, options)
    def create(self, params: models.AdminConnectorsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminConnectorsCreateResponse]:
        return self._client.request('openAPICreateConnector', {}, params, options)
    def update(self, resource_Id: str | int, params: models.AdminConnectorsUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminConnectorsUpdateResponse]:
        return self._client.request('openAPIUpdateConnector', {'resourceId': resource_Id}, params, options)
    def delete(self, resource_Id: str | int, params: models.AdminConnectorsDeleteParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminConnectorsDeleteResponse]:
        return self._client.request('openAPIDeleteConnector', {'resourceId': resource_Id}, params, options)
class AdminConnectorPoliciesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AdminConnectorPoliciesListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminConnectorPoliciesListResponse]:
        return self._client.request('openAPIListConnectorPolicies', {}, params, options)
    def iterate(self, params: models.AdminConnectorPoliciesListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListConnectorPolicies', {}, params, options)
    def create(self, params: models.AdminConnectorPoliciesCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminConnectorPoliciesCreateResponse]:
        return self._client.request('openAPICreateConnectorPolicy', {}, params, options)
    def update(self, policy_Id: str | int, params: models.AdminConnectorPoliciesUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminConnectorPoliciesUpdateResponse]:
        return self._client.request('openAPIUpdateConnectorPolicy', {'policyId': policy_Id}, params, options)
    def delete(self, policy_Id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminConnectorPoliciesDeleteResponse]:
        return self._client.request('openAPIDeleteConnectorPolicy', {'policyId': policy_Id}, None, options)
class AdminConnectorCategoriesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AdminConnectorCategoriesListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminConnectorCategoriesListResponse]:
        return self._client.request('openAPIListConnectorCategories', {}, params, options)
    def iterate(self, params: models.AdminConnectorCategoriesListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListConnectorCategories', {}, params, options)
    def create(self, params: models.AdminConnectorCategoriesCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminConnectorCategoriesCreateResponse]:
        return self._client.request('openAPICreateConnectorCategory', {}, params, options)
    def update(self, category_Id: str | int, params: models.AdminConnectorCategoriesUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminConnectorCategoriesUpdateResponse]:
        return self._client.request('openAPIUpdateConnectorCategory', {'categoryId': category_Id}, params, options)
    def delete(self, category_Id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminConnectorCategoriesDeleteResponse]:
        return self._client.request('openAPIDeleteConnectorCategory', {'categoryId': category_Id}, None, options)
class AdminConnectorAccessPolicyResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, *, options: RequestOptions | None = None) -> Response[models.AdminConnectorAccessPolicyRetrieveResponse]:
        return self._client.request('openAPIGetConnectorAccessPolicy', {}, None, options)
    def update(self, params: models.AdminConnectorAccessPolicyUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminConnectorAccessPolicyUpdateResponse]:
        return self._client.request('openAPIUpdateConnectorAccessPolicy', {}, params, options)
class AdminClientFeedbackReadResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, feedback_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminClientFeedbackReadCreateResponse]:
        return self._client.request('openAPIReadFeedback', {'feedback_id': feedback_id}, None, options)
class AdminClientFeedbackResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.read = AdminClientFeedbackReadResource(client)
    def list(self, params: models.AdminClientFeedbackListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminClientFeedbackListResponse]:
        return self._client.request('openAPIPullFeedback', {}, params, options)
    def iterate(self, params: models.AdminClientFeedbackListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIPullFeedback', {}, params, options)
class AdminClientDownloadsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AdminClientDownloadsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminClientDownloadsListResponse]:
        return self._client.request('openAPIListClientDownloads', {}, params, options)
class AdminClientAppVersionsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AdminClientAppVersionsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminClientAppVersionsListResponse]:
        return self._client.request('openAPIListClientAppVersions', {}, params, options)
    def iterate(self, params: models.AdminClientAppVersionsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListClientAppVersions', {}, params, options)
class AdminAuditLogsSearchResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, params: models.AdminAuditLogsSearchRetrieveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminAuditLogsSearchRetrieveResponse]:
        return self._client.request('openAPISearchAuditLogs', {}, params, options)
class AdminAuditLogsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.search = AdminAuditLogsSearchResource(client)
    def list(self, params: models.AdminAuditLogsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminAuditLogsListResponse]:
        return self._client.request('openAPIPullAuditLogs', {}, params, options)
    def iterate(self, params: models.AdminAuditLogsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIPullAuditLogs', {}, params, options)
class AdminAppUserTokensResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, params: models.AdminAppUserTokensCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminAppUserTokensCreateResponse]:
        return self._client.request('openAPIIssueAppUserToken', {}, params, options)
class AdminAnalyticsUsageMembersDailyTrendResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, user_id: str | int, params: models.AdminAnalyticsUsageMembersDailyTrendRetrieveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminAnalyticsUsageMembersDailyTrendRetrieveResponse]:
        return self._client.request('openAPIGetAnalyticsMemberDailyTrend', {'user_id': user_id}, params, options)
class AdminAnalyticsUsageMembersResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.daily_Trend = AdminAnalyticsUsageMembersDailyTrendResource(client)
    def list(self, params: models.AdminAnalyticsUsageMembersListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminAnalyticsUsageMembersListResponse]:
        return self._client.request('openAPIListAnalyticsMemberUsage', {}, params, options)
    def iterate(self, params: models.AdminAnalyticsUsageMembersListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListAnalyticsMemberUsage', {}, params, options)
class AdminAnalyticsUsageMemberExportResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, params: models.AdminAnalyticsUsageMemberExportCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminAnalyticsUsageMemberExportCreateResponse]:
        return self._client.request('openAPIExportAnalyticsMemberUsage', {}, params, options)
class AdminAnalyticsUsageLatestDsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, *, options: RequestOptions | None = None) -> Response[models.AdminAnalyticsUsageLatestDsRetrieveResponse]:
        return self._client.request('openAPIGetAnalyticsUsageLatestDS', {}, None, options)
class AdminAnalyticsUsageDepartmentsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AdminAnalyticsUsageDepartmentsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminAnalyticsUsageDepartmentsListResponse]:
        return self._client.request('openAPIListAnalyticsDepartmentUsage', {}, params, options)
class AdminAnalyticsUsageResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.departments = AdminAnalyticsUsageDepartmentsResource(client)
        self.latest_Ds = AdminAnalyticsUsageLatestDsResource(client)
        self.member_Export = AdminAnalyticsUsageMemberExportResource(client)
        self.members = AdminAnalyticsUsageMembersResource(client)
class AdminAnalyticsDashboardOverviewResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, params: models.AdminAnalyticsDashboardOverviewRetrieveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminAnalyticsDashboardOverviewRetrieveResponse]:
        return self._client.request('openAPIGetAnalyticsOrgOverview', {}, params, options)
class AdminAnalyticsDashboardLatestDsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, *, options: RequestOptions | None = None) -> Response[models.AdminAnalyticsDashboardLatestDsRetrieveResponse]:
        return self._client.request('openAPIGetAnalyticsDashboardLatestDS', {}, None, options)
class AdminAnalyticsDashboardResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.latest_Ds = AdminAnalyticsDashboardLatestDsResource(client)
        self.overview = AdminAnalyticsDashboardOverviewResource(client)
class AdminAnalyticsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.dashboard = AdminAnalyticsDashboardResource(client)
        self.usage = AdminAnalyticsUsageResource(client)
class AdminAiLogsExportResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, params: models.AdminAiLogsExportRetrieveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminAiLogsExportRetrieveResponse]:
        return self._client.request('openAPIExportAILogs', {}, params, options)
class AdminAiLogsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.export = AdminAiLogsExportResource(client)
    def list(self, params: models.AdminAiLogsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminAiLogsListResponse]:
        return self._client.request('openAPIListAILogs', {}, params, options)
    def iterate(self, params: models.AdminAiLogsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListAILogs', {}, params, options)
    def retrieve(self, event_id: str | int, params: models.AdminAiLogsRetrieveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminAiLogsRetrieveResponse]:
        return self._client.request('openAPIGetAILog', {'event_id': event_id}, params, options)
class AdminAdminRolesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AdminAdminRolesListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminAdminRolesListResponse]:
        return self._client.request('openAPIListAdminRoles', {}, params, options)
    def iterate(self, params: models.AdminAdminRolesListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListAdminRoles', {}, params, options)
    def create(self, params: models.AdminAdminRolesCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminAdminRolesCreateResponse]:
        return self._client.request('openAPICreateAdminRole', {}, params, options)
    def update(self, role_Id: str | int, params: models.AdminAdminRolesUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminAdminRolesUpdateResponse]:
        return self._client.request('openAPIUpdateAdminRole', {'roleId': role_Id}, params, options)
    def delete(self, role_Id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminAdminRolesDeleteResponse]:
        return self._client.request('openAPIDeleteAdminRole', {'roleId': role_Id}, None, options)
class AdminAdminMenuPermissionsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, *, options: RequestOptions | None = None) -> Response[models.AdminAdminMenuPermissionsListResponse]:
        return self._client.request('openAPIListAdminMenuPermissions', {}, None, options)
class AdminResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.admin_Menu_Permissions = AdminAdminMenuPermissionsResource(client)
        self.admin_Roles = AdminAdminRolesResource(client)
        self.ai_Logs = AdminAiLogsResource(client)
        self.analytics = AdminAnalyticsResource(client)
        self.app_User_Tokens = AdminAppUserTokensResource(client)
        self.audit_Logs = AdminAuditLogsResource(client)
        self.client_App_Versions = AdminClientAppVersionsResource(client)
        self.client_Downloads = AdminClientDownloadsResource(client)
        self.client_Feedback = AdminClientFeedbackResource(client)
        self.connector_Access_Policy = AdminConnectorAccessPolicyResource(client)
        self.connector_Categories = AdminConnectorCategoriesResource(client)
        self.connector_Policies = AdminConnectorPoliciesResource(client)
        self.connectors = AdminConnectorsResource(client)
        self.departments = AdminDepartmentsResource(client)
        self.directory_Sync = AdminDirectorySyncResource(client)
        self.environment_Packages = AdminEnvironmentPackagesResource(client)
        self.environment_Variables = AdminEnvironmentVariablesResource(client)
        self.expert_Suite_Categories = AdminExpertSuiteCategoriesResource(client)
        self.expert_Suite_Policies = AdminExpertSuitePoliciesResource(client)
        self.expert_Suite_Upload_Reviews = AdminExpertSuiteUploadReviewsResource(client)
        self.expert_Suites = AdminExpertSuitesResource(client)
        self.force_Logout_Tasks = AdminForceLogoutTasksResource(client)
        self.hook_Policies = AdminHookPoliciesResource(client)
        self.im_Channels = AdminImChannelsResource(client)
        self.individual_Quota_Configs = AdminIndividualQuotaConfigsResource(client)
        self.join_Requests = AdminJoinRequestsResource(client)
        self.mail_Servers = AdminMailServersResource(client)
        self.mail_Templates = AdminMailTemplatesResource(client)
        self.mail_Tests = AdminMailTestsResource(client)
        self.managed_Agent_Policies = AdminManagedAgentPoliciesResource(client)
        self.managed_Agents = AdminManagedAgentsResource(client)
        self.metering_Policy = AdminMeteringPolicyResource(client)
        self.model_Policies = AdminModelPoliciesResource(client)
        self.models = AdminModelsResource(client)
        self.network_Ranges = AdminNetworkRangesResource(client)
        self.open_Platform = AdminOpenPlatformResource(client)
        self.organization = AdminOrganizationResource(client)
        self.personalization = AdminPersonalizationResource(client)
        self.policy_Delivery_Configs = AdminPolicyDeliveryConfigsResource(client)
        self.quota_Balance = AdminQuotaBalanceResource(client)
        self.quota_Policies = AdminQuotaPoliciesResource(client)
        self.resolved_User_Quota_Queries = AdminResolvedUserQuotaQueriesResource(client)
        self.resource_Uploads = AdminResourceUploadsResource(client)
        self.seat_Requests = AdminSeatRequestsResource(client)
        self.seats = AdminSeatsResource(client)
        self.sensitive_Word_Libraries = AdminSensitiveWordLibrariesResource(client)
        self.skill_Categories = AdminSkillCategoriesResource(client)
        self.skill_Policies = AdminSkillPoliciesResource(client)
        self.skill_Upload_Reviews = AdminSkillUploadReviewsResource(client)
        self.skills = AdminSkillsResource(client)
        self.trusted_Device_Policies = AdminTrustedDevicePoliciesResource(client)
        self.trusted_Device_Requests = AdminTrustedDeviceRequestsResource(client)
        self.trusted_Devices = AdminTrustedDevicesResource(client)
        self.user_Groups = AdminUserGroupsResource(client)
        self.user_Logs = AdminUserLogsResource(client)
        self.users = AdminUsersResource(client)
        self.managed_Agent_Release_Requests = AdminManagedAgentReleaseRequestsResource(client)
class QwenWorkAdmin(AdminResource):
    def __init__(self, base_url: str, api_key: str, **kwargs):
        super().__init__(Client(base_url, api_key, plane='admin', token_provider=None, **kwargs))
    def close(self): self._client.close()
    def __enter__(self): return self
    def __exit__(self, *args): self.close()
class QwenWorkApp(AppResource):
    def __init__(self, base_url: str, access_token: str | None = None, token_provider=None, **kwargs):
        super().__init__(Client(base_url, access_token, plane='app', token_provider=token_provider, **kwargs))
    def close(self): self._client.close()
    def __enter__(self): return self
    def __exit__(self, *args): self.close()
