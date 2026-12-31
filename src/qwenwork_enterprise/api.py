# Generated. Do not edit.
from __future__ import annotations
from typing import Any
from .core import Client, Resource, UploadResource, RequestOptions, Response, EventStream
from . import models
class AppDeploymentsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AppDeploymentsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDeploymentsListResponse]:
        return self._client.request('appClaudeListDeployments', {}, params, options)
    def iterate(self, params: models.AppDeploymentsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('appClaudeListDeployments', {}, params, options)
    def create(self, params: models.AppDeploymentsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDeploymentsCreateResponse]:
        return self._client.request('appClaudeCreateDeployment', {}, params, options)
    def retrieve(self, deployment_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppDeploymentsRetrieveResponse]:
        return self._client.request('appClaudeGetDeployment', {'deployment_id': deployment_id}, None, options)
    def update(self, deployment_id: str | int, params: models.AppDeploymentsUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDeploymentsUpdateResponse]:
        return self._client.request('appClaudeUpdateDeployment', {'deployment_id': deployment_id}, params, options)
    def archive(self, deployment_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppDeploymentsArchiveResponse]:
        return self._client.request('appClaudeArchiveDeployment', {'deployment_id': deployment_id}, None, options)
    def pause(self, deployment_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppDeploymentsPauseResponse]:
        return self._client.request('appClaudePauseDeployment', {'deployment_id': deployment_id}, None, options)
    def run(self, deployment_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppDeploymentsRunResponse]:
        return self._client.request('appClaudeRunDeployment', {'deployment_id': deployment_id}, None, options)
    def unpause(self, deployment_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppDeploymentsUnpauseResponse]:
        return self._client.request('appClaudeUnpauseDeployment', {'deployment_id': deployment_id}, None, options)
class AppDeploymentRunsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AppDeploymentRunsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDeploymentRunsListResponse]:
        return self._client.request('appClaudeListDeploymentRuns', {}, params, options)
    def iterate(self, params: models.AppDeploymentRunsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('appClaudeListDeploymentRuns', {}, params, options)
    def retrieve(self, deployment_run_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppDeploymentRunsRetrieveResponse]:
        return self._client.request('appClaudeGetDeploymentRun', {'deployment_run_id': deployment_run_id}, None, options)
class AppSessionsReadPositionResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def update(self, session_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppSessionsReadPositionUpdateResponse]:
        return self._client.request('appManagedReadPosition', {'session_id': session_id}, None, options)
class AppSessionsRecentResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AppSessionsRecentListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppSessionsRecentListResponse]:
        return self._client.request('appClaudeListRecentSessions', {}, params, options)
    def iterate(self, params: models.AppSessionsRecentListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('appClaudeListRecentSessions', {}, params, options)
class AppSessionsPinnedResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AppSessionsPinnedListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppSessionsPinnedListResponse]:
        return self._client.request('appClaudeListPinnedSessions', {}, params, options)
    def iterate(self, params: models.AppSessionsPinnedListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('appClaudeListPinnedSessions', {}, params, options)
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
        self.pinned = AppSessionsPinnedResource(client)
        self.recent = AppSessionsRecentResource(client)
        self.read_position = AppSessionsReadPositionResource(client)
        self.read_Position = self.read_position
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
    def preflight(self, params: models.AppAgentsPreflightParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppAgentsPreflightResponse]:
        return self._client.request('appClaudePreflightAgent', {}, params, options)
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
class AppDriveRecentAccessesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AppDriveRecentAccessesListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveRecentAccessesListResponse]:
        return self._client.request('app-get-recent-accesses', {}, params, options)
    def iterate(self, params: models.AppDriveRecentAccessesListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('app-get-recent-accesses', {}, params, options)
    def delete(self, resource_type: str | int, resource_id: str | int, params: models.AppDriveRecentAccessesDeleteParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveRecentAccessesDeleteResponse]:
        return self._client.request('app-delete-recent-accesses-resource_type-resource_id', {'resource_type': resource_type, 'resource_id': resource_id}, params, options)
class AppDriveCollabLinksResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, space: str | int, collection: str | int, params: models.AppDriveCollabLinksCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveCollabLinksCreateResponse]:
        return self._client.request('barn.POST./api/openapi/app/v1/drive/collab/:space/:collection/links', {'space': space, 'collection': collection}, params, options)
class AppDriveCollabImportsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, space: str | int, collection: str | int, params: models.AppDriveCollabImportsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveCollabImportsCreateResponse]:
        return self._client.request('barn.POST./api/openapi/app/v1/drive/collab/:space/:collection/imports', {'space': space, 'collection': collection}, params, options)
class AppDriveCollabFilesDownloadResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, space: str | int, collection: str | int, params: models.AppDriveCollabFilesDownloadRetrieveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveCollabFilesDownloadRetrieveResponse]:
        return self._client.request('barn.GET./api/openapi/app/v1/drive/collab/:space/:collection/files/download', {'space': space, 'collection': collection}, params, options)
class AppDriveCollabFilesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.download = AppDriveCollabFilesDownloadResource(client)
class AppDriveCollabDirectoriesChildrenResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, space: str | int, collection: str | int, params: models.AppDriveCollabDirectoriesChildrenListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveCollabDirectoriesChildrenListResponse]:
        return self._client.request('barn.GET./api/openapi/app/v1/drive/collab/:space/:collection/directories/children', {'space': space, 'collection': collection}, params, options)
    def iterate(self, space: str | int, collection: str | int, params: models.AppDriveCollabDirectoriesChildrenListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('barn.GET./api/openapi/app/v1/drive/collab/:space/:collection/directories/children', {'space': space, 'collection': collection}, params, options)
class AppDriveCollabDirectoriesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.children = AppDriveCollabDirectoriesChildrenResource(client)
    def create(self, space: str | int, collection: str | int, params: models.AppDriveCollabDirectoriesCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveCollabDirectoriesCreateResponse]:
        return self._client.request('barn.POST./api/openapi/app/v1/drive/collab/:space/:collection/directories', {'space': space, 'collection': collection}, params, options)
class AppDriveCollabUploadsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def delete(self, space: str | int, id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppDriveCollabUploadsDeleteResponse]:
        return self._client.request('barn.DELETE./api/openapi/app/v1/drive/collab/:space/uploads/:id', {'space': space, 'id': id}, None, options)
    def retrieve(self, space: str | int, id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppDriveCollabUploadsRetrieveResponse]:
        return self._client.request('barn.GET./api/openapi/app/v1/drive/collab/:space/uploads/:id', {'space': space, 'id': id}, None, options)
    def complete(self, space: str | int, id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppDriveCollabUploadsCompleteResponse]:
        return self._client.request('barn.POST./api/openapi/app/v1/drive/collab/:space/uploads/:id/complete', {'space': space, 'id': id}, None, options)
    def create(self, space: str | int, collection: str | int, params: models.AppDriveCollabUploadsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveCollabUploadsCreateResponse]:
        return self._client.request('barn.POST./api/openapi/app/v1/drive/collab/:space/:collection/uploads', {'space': space, 'collection': collection}, params, options)
class AppDriveCollabEntriesPreviewResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, space: str | int, id: str | int, params: models.AppDriveCollabEntriesPreviewRetrieveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveCollabEntriesPreviewRetrieveResponse]:
        return self._client.request('barn.GET./api/openapi/app/v1/drive/collab/:space/entries/:id/preview', {'space': space, 'id': id}, params, options)
    def refresh(self, space: str | int, id: str | int, params: models.AppDriveCollabEntriesPreviewRefreshParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveCollabEntriesPreviewRefreshResponse]:
        return self._client.request('barn.POST./api/openapi/app/v1/drive/collab/:space/entries/:id/preview/refresh', {'space': space, 'id': id}, params, options)
class AppDriveCollabEntriesLearningResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, space: str | int, id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppDriveCollabEntriesLearningRetrieveResponse]:
        return self._client.request('barn.GET./api/openapi/app/v1/drive/collab/:space/entries/:id/learning', {'space': space, 'id': id}, None, options)
class AppDriveCollabEntriesDownloadResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, space: str | int, id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppDriveCollabEntriesDownloadRetrieveResponse]:
        return self._client.request('barn.GET./api/openapi/app/v1/drive/collab/:space/entries/:id/download', {'space': space, 'id': id}, None, options)
class AppDriveCollabEntriesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.download = AppDriveCollabEntriesDownloadResource(client)
        self.learning = AppDriveCollabEntriesLearningResource(client)
        self.preview = AppDriveCollabEntriesPreviewResource(client)
    def search(self, space: str | int, params: models.AppDriveCollabEntriesSearchParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveCollabEntriesSearchResponse]:
        return self._client.request('barn.GET./api/openapi/app/v1/drive/collab/:space/entries/search', {'space': space}, params, options)
    def retrieve(self, space: str | int, id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppDriveCollabEntriesRetrieveResponse]:
        return self._client.request('barn.GET./api/openapi/app/v1/drive/collab/:space/entries/:id', {'space': space, 'id': id}, None, options)
    def list(self, space: str | int, collection: str | int, params: models.AppDriveCollabEntriesListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveCollabEntriesListResponse]:
        return self._client.request('barn.GET./api/openapi/app/v1/drive/collab/:space/:collection/entries', {'space': space, 'collection': collection}, params, options)
    def copy(self, space: str | int, collection: str | int, params: models.AppDriveCollabEntriesCopyParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveCollabEntriesCopyResponse]:
        return self._client.request('barn.POST./api/openapi/app/v1/drive/collab/:space/:collection/entries/copy', {'space': space, 'collection': collection}, params, options)
    def delete(self, space: str | int, collection: str | int, params: models.AppDriveCollabEntriesDeleteParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveCollabEntriesDeleteResponse]:
        return self._client.request('barn.POST./api/openapi/app/v1/drive/collab/:space/:collection/entries/delete', {'space': space, 'collection': collection}, params, options)
    def move(self, space: str | int, collection: str | int, params: models.AppDriveCollabEntriesMoveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveCollabEntriesMoveResponse]:
        return self._client.request('barn.POST./api/openapi/app/v1/drive/collab/:space/:collection/entries/move', {'space': space, 'collection': collection}, params, options)
class AppDriveCollabResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.entries = AppDriveCollabEntriesResource(client)
        self.uploads = AppDriveCollabUploadsResource(client)
        self.directories = AppDriveCollabDirectoriesResource(client)
        self.files = AppDriveCollabFilesResource(client)
        self.imports = AppDriveCollabImportsResource(client)
        self.links = AppDriveCollabLinksResource(client)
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
class AppDriveArtifactsAccessResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, resource_type: str | int, resource_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppDriveArtifactsAccessCreateResponse]:
        return self._client.request('app-post-artifacts-resource_type-resource_id-access', {'resource_type': resource_type, 'resource_id': resource_id}, None, options)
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
    def batch_create(self, params: models.AppDriveArtifactsThumbnailsBatchCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveArtifactsThumbnailsBatchCreateResponse]:
        return self._client.request('app-post-artifacts-thumbnails-batch-create', {}, params, options)
    batch_Create = batch_create
    def batch_get(self, params: models.AppDriveArtifactsThumbnailsBatchGetParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveArtifactsThumbnailsBatchGetResponse]:
        return self._client.request('app-post-artifacts-thumbnails-batch-get', {}, params, options)
    batch_Get = batch_get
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
    def batch_get(self, params: models.AppDriveArtifactsFavoritesBatchGetParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveArtifactsFavoritesBatchGetResponse]:
        return self._client.request('app-post-artifacts-favorites-batch-get', {}, params, options)
    batch_Get = batch_get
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
    def batch_get(self, params: models.AppDriveArtifactsAccessesBatchGetParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveArtifactsAccessesBatchGetResponse]:
        return self._client.request('app-post-artifacts-accesses-batch-get', {}, params, options)
    batch_Get = batch_get
class AppDriveArtifactsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.accesses = AppDriveArtifactsAccessesResource(client)
        self.capabilities = AppDriveArtifactsCapabilitiesResource(client)
        self.categories = AppDriveArtifactsCategoriesResource(client)
        self.favorites = AppDriveArtifactsFavoritesResource(client)
        self.thumbnail_operations = AppDriveArtifactsThumbnailOperationsResource(client)
        self.thumbnail_Operations = self.thumbnail_operations
        self.thumbnails = AppDriveArtifactsThumbnailsResource(client)
        self.download = AppDriveArtifactsDownloadResource(client)
        self.origin = AppDriveArtifactsOriginResource(client)
        self.preview = AppDriveArtifactsPreviewResource(client)
        self.share = AppDriveArtifactsShareResource(client)
        self.access = AppDriveArtifactsAccessResource(client)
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
        self.direct_uploads = AppDriveDirectUploadsResource(client)
        self.direct_Uploads = self.direct_uploads
        self.directories = AppDriveDirectoriesResource(client)
        self.files = AppDriveFilesResource(client)
        self.quota = AppDriveQuotaResource(client)
        self.search = AppDriveSearchResource(client)
        self.shares = AppDriveSharesResource(client)
        self.collab = AppDriveCollabResource(client)
        self.recent_accesses = AppDriveRecentAccessesResource(client)
        self.recent_Accesses = self.recent_accesses
    def copy(self, path: str | int, params: models.AppDriveCopyParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppDriveCopyResponse]:
        return self._client.request('app-post-copy-path', {'path': path}, params, options)
class AppQuotaResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, params: models.AppQuotaRetrieveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppQuotaRetrieveResponse]:
        return self._client.request('consoleGetPersonalQuota', {}, params, options)
class AppBillingsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AppBillingsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppBillingsListResponse]:
        return self._client.request('appListBillingHistory', {}, params, options)
class AppAiAssetsUpdatesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def query(self, params: models.AppAiAssetsUpdatesQueryParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsUpdatesQueryResponse]:
        return self._client.request('appQueryAIAssetUpdates', {}, params, options)
class AppAiAssetsPersonalSkillsUploadCredentialsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsPersonalSkillsUploadCredentialsCreateResponse]:
        return self._client.request('appUploadPersonalSkill', {}, None, options)
class AppAiAssetsPersonalSkillsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.upload_credentials = AppAiAssetsPersonalSkillsUploadCredentialsResource(client)
        self.upload_Credentials = self.upload_credentials
    def list(self, params: models.AppAiAssetsPersonalSkillsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsPersonalSkillsListResponse]:
        return self._client.request('appListPersonalSkills', {}, params, options)
    def iterate(self, params: models.AppAiAssetsPersonalSkillsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('appListPersonalSkills', {}, params, options)
    def create(self, params: models.AppAiAssetsPersonalSkillsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsPersonalSkillsCreateResponse]:
        return self._client.request('appCreatePersonalSkill', {}, params, options)
    def delete(self, id: str | int, params: models.AppAiAssetsPersonalSkillsDeleteParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsPersonalSkillsDeleteResponse]:
        return self._client.request('appDeletePersonalSkill', {'id': id}, params, options)
    def retrieve(self, id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppAiAssetsPersonalSkillsRetrieveResponse]:
        return self._client.request('appGetPersonalSkill', {'id': id}, None, options)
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
        self.upload_credentials = AppAiAssetsSkillSubmissionsUploadCredentialsResource(client)
        self.upload_Credentials = self.upload_credentials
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
        self.upload_credentials = AppAiAssetsExpertKitSubmissionsUploadCredentialsResource(client)
        self.upload_Credentials = self.upload_credentials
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
        self.authorization_attempts = AppAiAssetsConnectorsAuthorizationAttemptsResource(client)
        self.authorization_Attempts = self.authorization_attempts
        self.connect_sessions = AppAiAssetsConnectorsConnectSessionsResource(client)
        self.connect_Sessions = self.connect_sessions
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
        self.authorization_attempts = AppAiAssetsAgentAuthorizationsVersionsConnectorsAuthorizationAttemptsResource(client)
        self.authorization_Attempts = self.authorization_attempts
        self.connect_sessions = AppAiAssetsAgentAuthorizationsVersionsConnectorsConnectSessionsResource(client)
        self.connect_Sessions = self.connect_sessions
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
        self.agent_authorizations = AppAiAssetsAgentAuthorizationsResource(client)
        self.agent_Authorizations = self.agent_authorizations
        self.agents = AppAiAssetsAgentsResource(client)
        self.builtin_connectors = AppAiAssetsBuiltinConnectorsResource(client)
        self.builtin_Connectors = self.builtin_connectors
        self.connectors = AppAiAssetsConnectorsResource(client)
        self.expert_kit_submissions = AppAiAssetsExpertKitSubmissionsResource(client)
        self.expert_Kit_Submissions = self.expert_kit_submissions
        self.expert_kits = AppAiAssetsExpertKitsResource(client)
        self.expert_Kits = self.expert_kits
        self.installations = AppAiAssetsInstallationsResource(client)
        self.preferences = AppAiAssetsPreferencesResource(client)
        self.skill_submissions = AppAiAssetsSkillSubmissionsResource(client)
        self.skill_Submissions = self.skill_submissions
        self.skills = AppAiAssetsSkillsResource(client)
        self.personal_skills = AppAiAssetsPersonalSkillsResource(client)
        self.personal_Skills = self.personal_skills
        self.updates = AppAiAssetsUpdatesResource(client)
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
    def run_once(self, task_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppSchedulerTasksRunOnceResponse]:
        return self._client.request('run-scheduled-task-once', {'task_id': task_id}, None, options)
    run_Once = run_once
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
        self.session_groups = AppSchedulerSessionGroupsResource(client)
        self.session_Groups = self.session_groups
        self.tasks = AppSchedulerTasksResource(client)
class AppNativeSessionsReadPositionResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def update(self, session_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AppNativeSessionsReadPositionUpdateResponse]:
        return self._client.request('update-read-position', {'session_id': session_id}, None, options)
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
    def retrieve(self, sandbox_id: str | int, params: models.AppNativeSessionsSandboxesRetrieveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AppNativeSessionsSandboxesRetrieveResponse]:
        return self._client.request('get-sandbox-info', {'sandbox_id': sandbox_id}, params, options)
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
        self.voice_input = AppNativeSessionsVoiceInputResource(client)
        self.voice_Input = self.voice_input
        self.children = AppNativeSessionsChildrenResource(client)
        self.events = AppNativeSessionsEventsResource(client)
        self.feedback_logs = AppNativeSessionsFeedbackLogsResource(client)
        self.feedback_Logs = self.feedback_logs
        self.output = AppNativeSessionsOutputResource(client)
        self.prompts = AppNativeSessionsPromptsResource(client)
        self.prompt_queue = AppNativeSessionsPromptQueueResource(client)
        self.prompt_Queue = self.prompt_queue
        self.questions = AppNativeSessionsQuestionsResource(client)
        self.turns = AppNativeSessionsTurnsResource(client)
        self.read_position = AppNativeSessionsReadPositionResource(client)
        self.read_Position = self.read_position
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
        self.ai_assets = AppAiAssetsResource(client)
        self.ai_Assets = self.ai_assets
        self.billings = AppBillingsResource(client)
        self.quota = AppQuotaResource(client)
        self.drive = AppDriveResource(client)
        self.feedback = AppFeedbackResource(client)
        self.agents = AppAgentsResource(client)
        self.sessions = AppSessionsResource(client)
        self.deployment_runs = AppDeploymentRunsResource(client)
        self.deployment_Runs = self.deployment_runs
        self.deployments = AppDeploymentsResource(client)
class AdminWebAccessPolicyGroupsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, *, options: RequestOptions | None = None) -> Response[models.AdminWebAccessPolicyGroupsListResponse]:
        return self._client.request('openAPIListWebPolicyGroups', {}, None, options)
    def create(self, params: models.AdminWebAccessPolicyGroupsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminWebAccessPolicyGroupsCreateResponse]:
        return self._client.request('openAPICreateWebPolicyGroup', {}, params, options)
    def match(self, params: models.AdminWebAccessPolicyGroupsMatchParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminWebAccessPolicyGroupsMatchResponse]:
        return self._client.request('openAPIMatchWebPolicyGroup', {}, params, options)
    def delete(self, group_id: str | int, params: models.AdminWebAccessPolicyGroupsDeleteParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminWebAccessPolicyGroupsDeleteResponse]:
        return self._client.request('openAPIDeleteWebPolicyGroup', {'group_id': group_id}, params, options)
    def retrieve(self, group_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminWebAccessPolicyGroupsRetrieveResponse]:
        return self._client.request('openAPIGetWebPolicyGroup', {'group_id': group_id}, None, options)
    def update(self, group_id: str | int, params: models.AdminWebAccessPolicyGroupsUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminWebAccessPolicyGroupsUpdateResponse]:
        return self._client.request('openAPIUpdateWebPolicyGroup', {'group_id': group_id}, params, options)
class AdminWebAccessResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.policy_groups = AdminWebAccessPolicyGroupsResource(client)
        self.policy_Groups = self.policy_groups
class AdminSpacesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AdminSpacesListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminSpacesListResponse]:
        return self._client.request('openAPIListOrganizationSpaces', {}, params, options)
    def iterate(self, params: models.AdminSpacesListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListOrganizationSpaces', {}, params, options)
    def create(self, params: models.AdminSpacesCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminSpacesCreateResponse]:
        return self._client.request('openAPICreateSpaceForEmployee', {}, params, options)
class AdminSpacePolicyMatchesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, params: models.AdminSpacePolicyMatchesRetrieveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminSpacePolicyMatchesRetrieveResponse]:
        return self._client.request('openAPIGetSpacePolicyMatch', {}, params, options)
class AdminSpacePolicyGroupsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, *, options: RequestOptions | None = None) -> Response[models.AdminSpacePolicyGroupsListResponse]:
        return self._client.request('openAPIListSpacePolicies', {}, None, options)
    def save(self, params: models.AdminSpacePolicyGroupsSaveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminSpacePolicyGroupsSaveResponse]:
        return self._client.request('openAPISaveSpacePolicy', {}, params, options)
    def delete(self, id: str | int, params: models.AdminSpacePolicyGroupsDeleteParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminSpacePolicyGroupsDeleteResponse]:
        return self._client.request('openAPIDeleteSpacePolicy', {'id': id}, params, options)
class AdminSkillPackagesDownloadResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, resource_Id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminSkillPackagesDownloadRetrieveResponse]:
        return self._client.request('openAPIDownloadSkillPackage', {'resourceId': resource_Id}, None, options)
class AdminSkillPackagesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.download = AdminSkillPackagesDownloadResource(client)
class AdminSessionTracesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, params: models.AdminSessionTracesRetrieveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminSessionTracesRetrieveResponse]:
        return self._client.request('openAPIGetSessionTrace', {}, params, options)
class AdminQuotaResetCalendarResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, *, options: RequestOptions | None = None) -> Response[models.AdminQuotaResetCalendarRetrieveResponse]:
        return self._client.request('openAPIGetQuotaCalendar', {}, None, options)
    def update(self, params: models.AdminQuotaResetCalendarUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminQuotaResetCalendarUpdateResponse]:
        return self._client.request('openAPIUpdateQuotaCalendar', {}, params, options)
    def preview(self, params: models.AdminQuotaResetCalendarPreviewParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminQuotaResetCalendarPreviewResponse]:
        return self._client.request('openAPIPreviewQuotaCalendar', {}, params, options)
class AdminQuotaResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.reset_calendar = AdminQuotaResetCalendarResource(client)
        self.reset_Calendar = self.reset_calendar
class AdminPublicationRequestsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AdminPublicationRequestsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminPublicationRequestsListResponse]:
        return self._client.request('openAPIListPublicationRequests', {}, params, options)
    def iterate(self, params: models.AdminPublicationRequestsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListPublicationRequests', {}, params, options)
class AdminPublicationPolicyMatchesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, params: models.AdminPublicationPolicyMatchesRetrieveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminPublicationPolicyMatchesRetrieveResponse]:
        return self._client.request('openAPIGetPublicationPolicyMatch', {}, params, options)
class AdminPublicationPoliciesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AdminPublicationPoliciesListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminPublicationPoliciesListResponse]:
        return self._client.request('openAPIListPublicationPolicies', {}, params, options)
    def iterate(self, params: models.AdminPublicationPoliciesListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListPublicationPolicies', {}, params, options)
    def create(self, params: models.AdminPublicationPoliciesCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminPublicationPoliciesCreateResponse]:
        return self._client.request('openAPICreatePublicationPolicy', {}, params, options)
    def delete(self, policy_id: str | int, params: models.AdminPublicationPoliciesDeleteParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminPublicationPoliciesDeleteResponse]:
        return self._client.request('openAPIDeletePublicationPolicy', {'policy_id': policy_id}, params, options)
    def retrieve(self, policy_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminPublicationPoliciesRetrieveResponse]:
        return self._client.request('openAPIGetPublicationPolicy', {'policy_id': policy_id}, None, options)
    def update(self, policy_id: str | int, params: models.AdminPublicationPoliciesUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminPublicationPoliciesUpdateResponse]:
        return self._client.request('openAPIUpdatePublicationPolicy', {'policy_id': policy_id}, params, options)
class AdminPagesPublicationRequestsRejectionsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, page_id: str | int, approval_id: str | int, params: models.AdminPagesPublicationRequestsRejectionsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminPagesPublicationRequestsRejectionsCreateResponse]:
        return self._client.request('openAPIRejectPublicationRequest', {'page_id': page_id, 'approval_id': approval_id}, params, options)
class AdminPagesPublicationRequestsPreviewsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, page_id: str | int, approval_id: str | int, params: models.AdminPagesPublicationRequestsPreviewsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminPagesPublicationRequestsPreviewsCreateResponse]:
        return self._client.request('openAPICreatePublicationRequestPreview', {'page_id': page_id, 'approval_id': approval_id}, params, options)
class AdminPagesPublicationRequestsFilesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, page_id: str | int, approval_id: str | int, params: models.AdminPagesPublicationRequestsFilesListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminPagesPublicationRequestsFilesListResponse]:
        return self._client.request('openAPIListPublicationRequestFiles', {'page_id': page_id, 'approval_id': approval_id}, params, options)
    def iterate(self, page_id: str | int, approval_id: str | int, params: models.AdminPagesPublicationRequestsFilesListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListPublicationRequestFiles', {'page_id': page_id, 'approval_id': approval_id}, params, options)
class AdminPagesPublicationRequestsApprovalsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, page_id: str | int, approval_id: str | int, params: models.AdminPagesPublicationRequestsApprovalsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminPagesPublicationRequestsApprovalsCreateResponse]:
        return self._client.request('openAPIApprovePublicationRequest', {'page_id': page_id, 'approval_id': approval_id}, params, options)
class AdminPagesPublicationRequestsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.approvals = AdminPagesPublicationRequestsApprovalsResource(client)
        self.files = AdminPagesPublicationRequestsFilesResource(client)
        self.previews = AdminPagesPublicationRequestsPreviewsResource(client)
        self.rejections = AdminPagesPublicationRequestsRejectionsResource(client)
    def retrieve(self, page_id: str | int, approval_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminPagesPublicationRequestsRetrieveResponse]:
        return self._client.request('openAPIGetPublicationRequest', {'page_id': page_id, 'approval_id': approval_id}, None, options)
class AdminPagesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.publication_requests = AdminPagesPublicationRequestsResource(client)
        self.publication_Requests = self.publication_requests
class AdminMeteringSourcesResolvedUserQuotaQueriesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, metering_source: str | int, params: models.AdminMeteringSourcesResolvedUserQuotaQueriesCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminMeteringSourcesResolvedUserQuotaQueriesCreateResponse]:
        return self._client.request('openAPIMeteringBatchUserQuotas', {'metering_source': metering_source}, params, options)
class AdminMeteringSourcesQuotaPoliciesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, metering_source: str | int, params: models.AdminMeteringSourcesQuotaPoliciesListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminMeteringSourcesQuotaPoliciesListResponse]:
        return self._client.request('openAPIMeteringListQuotaPolicies', {'metering_source': metering_source}, params, options)
    def iterate(self, metering_source: str | int, params: models.AdminMeteringSourcesQuotaPoliciesListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIMeteringListQuotaPolicies', {'metering_source': metering_source}, params, options)
    def create(self, metering_source: str | int, params: models.AdminMeteringSourcesQuotaPoliciesCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminMeteringSourcesQuotaPoliciesCreateResponse]:
        return self._client.request('openAPIMeteringCreateQuotaPolicy', {'metering_source': metering_source}, params, options)
    def delete(self, metering_source: str | int, policy_Id: str | int, params: models.AdminMeteringSourcesQuotaPoliciesDeleteParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminMeteringSourcesQuotaPoliciesDeleteResponse]:
        return self._client.request('openAPIMeteringDeleteQuotaPolicy', {'metering_source': metering_source, 'policyId': policy_Id}, params, options)
    def update(self, metering_source: str | int, policy_Id: str | int, params: models.AdminMeteringSourcesQuotaPoliciesUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminMeteringSourcesQuotaPoliciesUpdateResponse]:
        return self._client.request('openAPIMeteringUpdateQuotaPolicy', {'metering_source': metering_source, 'policyId': policy_Id}, params, options)
class AdminMeteringSourcesQuotaBalanceResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, metering_source: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminMeteringSourcesQuotaBalanceRetrieveResponse]:
        return self._client.request('openAPIMeteringGetQuotaBalance', {'metering_source': metering_source}, None, options)
class AdminMeteringSourcesMeteringPolicyResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, metering_source: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminMeteringSourcesMeteringPolicyRetrieveResponse]:
        return self._client.request('openAPIMeteringGetMeteringPolicy', {'metering_source': metering_source}, None, options)
class AdminMeteringSourcesIndividualQuotaConfigsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, metering_source: str | int, params: models.AdminMeteringSourcesIndividualQuotaConfigsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminMeteringSourcesIndividualQuotaConfigsListResponse]:
        return self._client.request('openAPIMeteringListIndividualQuotas', {'metering_source': metering_source}, params, options)
    def iterate(self, metering_source: str | int, params: models.AdminMeteringSourcesIndividualQuotaConfigsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIMeteringListIndividualQuotas', {'metering_source': metering_source}, params, options)
    def create(self, metering_source: str | int, params: models.AdminMeteringSourcesIndividualQuotaConfigsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminMeteringSourcesIndividualQuotaConfigsCreateResponse]:
        return self._client.request('openAPIMeteringCreateIndividualQuota', {'metering_source': metering_source}, params, options)
    def delete(self, metering_source: str | int, user_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminMeteringSourcesIndividualQuotaConfigsDeleteResponse]:
        return self._client.request('openAPIMeteringDeleteIndividualQuota', {'metering_source': metering_source, 'user_id': user_id}, None, options)
    def retrieve(self, metering_source: str | int, user_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminMeteringSourcesIndividualQuotaConfigsRetrieveResponse]:
        return self._client.request('openAPIMeteringGetIndividualQuota', {'metering_source': metering_source, 'user_id': user_id}, None, options)
    def update(self, metering_source: str | int, user_id: str | int, params: models.AdminMeteringSourcesIndividualQuotaConfigsUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminMeteringSourcesIndividualQuotaConfigsUpdateResponse]:
        return self._client.request('openAPIMeteringUpdateIndividualQuota', {'metering_source': metering_source, 'user_id': user_id}, params, options)
class AdminMeteringSourcesAnalyticsUsageMembersDailyTrendResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, metering_source: str | int, user_id: str | int, params: models.AdminMeteringSourcesAnalyticsUsageMembersDailyTrendRetrieveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminMeteringSourcesAnalyticsUsageMembersDailyTrendRetrieveResponse]:
        return self._client.request('openAPIMeteringGetAnalyticsMemberDailyTrend', {'metering_source': metering_source, 'user_id': user_id}, params, options)
class AdminMeteringSourcesAnalyticsUsageMembersResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.daily_trend = AdminMeteringSourcesAnalyticsUsageMembersDailyTrendResource(client)
        self.daily_Trend = self.daily_trend
    def list(self, metering_source: str | int, params: models.AdminMeteringSourcesAnalyticsUsageMembersListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminMeteringSourcesAnalyticsUsageMembersListResponse]:
        return self._client.request('openAPIMeteringListAnalyticsMemberUsage', {'metering_source': metering_source}, params, options)
    def iterate(self, metering_source: str | int, params: models.AdminMeteringSourcesAnalyticsUsageMembersListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIMeteringListAnalyticsMemberUsage', {'metering_source': metering_source}, params, options)
class AdminMeteringSourcesAnalyticsUsageMemberExportResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, metering_source: str | int, params: models.AdminMeteringSourcesAnalyticsUsageMemberExportCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminMeteringSourcesAnalyticsUsageMemberExportCreateResponse]:
        return self._client.request('openAPIMeteringExportAnalyticsMemberUsage', {'metering_source': metering_source}, params, options)
class AdminMeteringSourcesAnalyticsUsageLatestDsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, metering_source: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminMeteringSourcesAnalyticsUsageLatestDsRetrieveResponse]:
        return self._client.request('openAPIMeteringGetAnalyticsUsageLatestDS', {'metering_source': metering_source}, None, options)
class AdminMeteringSourcesAnalyticsUsageDepartmentsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, metering_source: str | int, params: models.AdminMeteringSourcesAnalyticsUsageDepartmentsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminMeteringSourcesAnalyticsUsageDepartmentsListResponse]:
        return self._client.request('openAPIMeteringListAnalyticsDepartmentUsage', {'metering_source': metering_source}, params, options)
class AdminMeteringSourcesAnalyticsUsageResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.departments = AdminMeteringSourcesAnalyticsUsageDepartmentsResource(client)
        self.latest_ds = AdminMeteringSourcesAnalyticsUsageLatestDsResource(client)
        self.latest_Ds = self.latest_ds
        self.member_export = AdminMeteringSourcesAnalyticsUsageMemberExportResource(client)
        self.member_Export = self.member_export
        self.members = AdminMeteringSourcesAnalyticsUsageMembersResource(client)
class AdminMeteringSourcesAnalyticsDashboardOverviewResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, metering_source: str | int, params: models.AdminMeteringSourcesAnalyticsDashboardOverviewRetrieveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminMeteringSourcesAnalyticsDashboardOverviewRetrieveResponse]:
        return self._client.request('openAPIMeteringGetAnalyticsOrgOverview', {'metering_source': metering_source}, params, options)
class AdminMeteringSourcesAnalyticsDashboardLatestDsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, metering_source: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminMeteringSourcesAnalyticsDashboardLatestDsRetrieveResponse]:
        return self._client.request('openAPIMeteringGetAnalyticsDashboardLatestDS', {'metering_source': metering_source}, None, options)
class AdminMeteringSourcesAnalyticsDashboardResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.latest_ds = AdminMeteringSourcesAnalyticsDashboardLatestDsResource(client)
        self.latest_Ds = self.latest_ds
        self.overview = AdminMeteringSourcesAnalyticsDashboardOverviewResource(client)
class AdminMeteringSourcesAnalyticsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.dashboard = AdminMeteringSourcesAnalyticsDashboardResource(client)
        self.usage = AdminMeteringSourcesAnalyticsUsageResource(client)
class AdminMeteringSourcesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.analytics = AdminMeteringSourcesAnalyticsResource(client)
        self.individual_quota_configs = AdminMeteringSourcesIndividualQuotaConfigsResource(client)
        self.individual_Quota_Configs = self.individual_quota_configs
        self.metering_policy = AdminMeteringSourcesMeteringPolicyResource(client)
        self.metering_Policy = self.metering_policy
        self.quota_balance = AdminMeteringSourcesQuotaBalanceResource(client)
        self.quota_Balance = self.quota_balance
        self.quota_policies = AdminMeteringSourcesQuotaPoliciesResource(client)
        self.quota_Policies = self.quota_policies
        self.resolved_user_quota_queries = AdminMeteringSourcesResolvedUserQuotaQueriesResource(client)
        self.resolved_User_Quota_Queries = self.resolved_user_quota_queries
class AdminMarketsEnterpriseItemsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def rename(self, id: str | int, params: models.AdminMarketsEnterpriseItemsRenameParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminMarketsEnterpriseItemsRenameResponse]:
        return self._client.request('openAPIRenameMarketItem', {'id': id}, params, options)
class AdminMarketsEnterpriseResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.items = AdminMarketsEnterpriseItemsResource(client)
class AdminMarketsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.enterprise = AdminMarketsEnterpriseResource(client)
class AdminManagedAgentTemplatesPublishRequestsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, id: str | int, params: models.AdminManagedAgentTemplatesPublishRequestsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedAgentTemplatesPublishRequestsCreateResponse]:
        return self._client.request('openAPIRequestManagedAgentTemplatePublish', {'id': id}, params, options)
class AdminManagedAgentTemplatesOfflineRequestsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, id: str | int, params: models.AdminManagedAgentTemplatesOfflineRequestsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedAgentTemplatesOfflineRequestsCreateResponse]:
        return self._client.request('openAPIRequestManagedAgentTemplateOffline', {'id': id}, params, options)
class AdminManagedAgentTemplatesEnablementResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def update(self, id: str | int, params: models.AdminManagedAgentTemplatesEnablementUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedAgentTemplatesEnablementUpdateResponse]:
        return self._client.request('openAPISetManagedAgentTemplateEnabled', {'id': id}, params, options)
class AdminManagedAgentTemplatesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.enablement = AdminManagedAgentTemplatesEnablementResource(client)
        self.offline_requests = AdminManagedAgentTemplatesOfflineRequestsResource(client)
        self.offline_Requests = self.offline_requests
        self.publish_requests = AdminManagedAgentTemplatesPublishRequestsResource(client)
        self.publish_Requests = self.publish_requests
    def list(self, params: models.AdminManagedAgentTemplatesListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedAgentTemplatesListResponse]:
        return self._client.request('openAPIListManagedAgentTemplates', {}, params, options)
    def iterate(self, params: models.AdminManagedAgentTemplatesListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListManagedAgentTemplates', {}, params, options)
    def create(self, params: models.AdminManagedAgentTemplatesCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedAgentTemplatesCreateResponse]:
        return self._client.request('openAPICreateManagedAgentTemplate', {}, params, options)
    def retrieve(self, id: str | int, params: models.AdminManagedAgentTemplatesRetrieveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedAgentTemplatesRetrieveResponse]:
        return self._client.request('openAPIGetManagedAgentTemplate', {'id': id}, params, options)
    def update(self, id: str | int, params: models.AdminManagedAgentTemplatesUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedAgentTemplatesUpdateResponse]:
        return self._client.request('openAPIUpdateManagedAgentTemplate', {'id': id}, params, options)
class AdminManagedAgentTemplateReviewsDecisionsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, id: str | int, params: models.AdminManagedAgentTemplateReviewsDecisionsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedAgentTemplateReviewsDecisionsCreateResponse]:
        return self._client.request('openAPIReviewManagedAgentTemplate', {'id': id}, params, options)
class AdminManagedAgentTemplateReviewsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.decisions = AdminManagedAgentTemplateReviewsDecisionsResource(client)
    def list(self, params: models.AdminManagedAgentTemplateReviewsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedAgentTemplateReviewsListResponse]:
        return self._client.request('openAPIListManagedAgentTemplateReviews', {}, params, options)
    def iterate(self, params: models.AdminManagedAgentTemplateReviewsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListManagedAgentTemplateReviews', {}, params, options)
    def retrieve(self, id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminManagedAgentTemplateReviewsRetrieveResponse]:
        return self._client.request('openAPIGetManagedAgentTemplateReview', {'id': id}, None, options)
class AdminManagedAgentFeaturePoliciesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, *, options: RequestOptions | None = None) -> Response[models.AdminManagedAgentFeaturePoliciesListResponse]:
        return self._client.request('openAPIListManagedAgentFeaturePolicies', {}, None, options)
    def save(self, params: models.AdminManagedAgentFeaturePoliciesSaveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedAgentFeaturePoliciesSaveResponse]:
        return self._client.request('openAPISaveManagedAgentFeaturePolicy', {}, params, options)
    def match(self, params: models.AdminManagedAgentFeaturePoliciesMatchParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedAgentFeaturePoliciesMatchResponse]:
        return self._client.request('openAPIMatchManagedAgentFeaturePolicy', {}, params, options)
    def delete(self, id: str | int, params: models.AdminManagedAgentFeaturePoliciesDeleteParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedAgentFeaturePoliciesDeleteResponse]:
        return self._client.request('openAPIDeleteManagedAgentFeaturePolicy', {'id': id}, params, options)
class AdminExpertSuitePackagesDownloadResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, resource_Id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminExpertSuitePackagesDownloadRetrieveResponse]:
        return self._client.request('openAPIDownloadExpertSuitePackage', {'resourceId': resource_Id}, None, options)
class AdminExpertSuitePackagesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.download = AdminExpertSuitePackagesDownloadResource(client)
class AdminManagedEnvironmentsVersionsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, id: str | int, params: models.AdminManagedEnvironmentsVersionsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedEnvironmentsVersionsListResponse]:
        return self._client.request('openAPIListManagedEnvironmentVersions', {'id': id}, params, options)
    def iterate(self, id: str | int, params: models.AdminManagedEnvironmentsVersionsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListManagedEnvironmentVersions', {'id': id}, params, options)
    def retrieve(self, id: str | int, revision: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminManagedEnvironmentsVersionsRetrieveResponse]:
        return self._client.request('openAPIGetManagedEnvironmentVersion', {'id': id, 'revision': revision}, None, options)
class AdminManagedEnvironmentsVerificationResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, id: str | int, params: models.AdminManagedEnvironmentsVerificationRetrieveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedEnvironmentsVerificationRetrieveResponse]:
        return self._client.request('openAPIGetEnvironmentVerification', {'id': id}, params, options)
class AdminManagedEnvironmentsArchivesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, id: str | int, params: models.AdminManagedEnvironmentsArchivesListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedEnvironmentsArchivesListResponse]:
        return self._client.request('openAPIListEnvironmentArchives', {'id': id}, params, options)
    def upload(self, id: str | int, params: models.AdminManagedEnvironmentsArchivesUploadParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedEnvironmentsArchivesUploadResponse]:
        return self._client.request('openAPIUploadEnvironmentArchive', {'id': id}, params, options)
class AdminManagedEnvironmentsChoicesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, params: models.AdminManagedEnvironmentsChoicesListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedEnvironmentsChoicesListResponse]:
        return self._client.request('openAPIListManagedEnvironmentChoices', {}, params, options)
    def iterate(self, params: models.AdminManagedEnvironmentsChoicesListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListManagedEnvironmentChoices', {}, params, options)
class AdminManagedEnvironmentsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.choices = AdminManagedEnvironmentsChoicesResource(client)
        self.archives = AdminManagedEnvironmentsArchivesResource(client)
        self.verification = AdminManagedEnvironmentsVerificationResource(client)
        self.versions = AdminManagedEnvironmentsVersionsResource(client)
    def list(self, params: models.AdminManagedEnvironmentsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedEnvironmentsListResponse]:
        return self._client.request('openAPIListManagedEnvironments', {}, params, options)
    def iterate(self, params: models.AdminManagedEnvironmentsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListManagedEnvironments', {}, params, options)
    def create(self, params: models.AdminManagedEnvironmentsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedEnvironmentsCreateResponse]:
        return self._client.request('openAPICreateManagedEnvironment', {}, params, options)
    def retrieve(self, id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminManagedEnvironmentsRetrieveResponse]:
        return self._client.request('openAPIGetManagedEnvironment', {'id': id}, None, options)
    def update(self, id: str | int, params: models.AdminManagedEnvironmentsUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedEnvironmentsUpdateResponse]:
        return self._client.request('openAPIUpdateManagedEnvironment', {'id': id}, params, options)
    def archive(self, id: str | int, params: models.AdminManagedEnvironmentsArchiveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedEnvironmentsArchiveResponse]:
        return self._client.request('openAPIArchiveManagedEnvironment', {'id': id}, params, options)
    def publish(self, id: str | int, params: models.AdminManagedEnvironmentsPublishParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedEnvironmentsPublishResponse]:
        return self._client.request('openAPIPublishEnvironment', {'id': id}, params, options)
    def verify(self, id: str | int, params: models.AdminManagedEnvironmentsVerifyParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedEnvironmentsVerifyResponse]:
        return self._client.request('openAPIVerifyEnvironment', {'id': id}, params, options)
class AdminConnectorUploadReviewsArtifactsDownloadResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, review_Id: str | int, artifact_Id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminConnectorUploadReviewsArtifactsDownloadRetrieveResponse]:
        return self._client.request('openAPIDownloadConnectorUploadReviewPackage', {'reviewId': review_Id, 'artifactId': artifact_Id}, None, options)
class AdminConnectorUploadReviewsArtifactsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.download = AdminConnectorUploadReviewsArtifactsDownloadResource(client)
class AdminConnectorUploadReviewsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.artifacts = AdminConnectorUploadReviewsArtifactsResource(client)
    def list(self, params: models.AdminConnectorUploadReviewsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminConnectorUploadReviewsListResponse]:
        return self._client.request('openAPIListConnectorUploadReviews', {}, params, options)
    def iterate(self, params: models.AdminConnectorUploadReviewsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListConnectorUploadReviews', {}, params, options)
    def retrieve(self, review_Id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminConnectorUploadReviewsRetrieveResponse]:
        return self._client.request('openAPIGetConnectorUploadReview', {'reviewId': review_Id}, None, options)
    def decision(self, review_Id: str | int, params: models.AdminConnectorUploadReviewsDecisionParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminConnectorUploadReviewsDecisionResponse]:
        return self._client.request('openAPIDecideConnectorUploadReview', {'reviewId': review_Id}, params, options)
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
        self.batch_deletions = AdminTrustedDevicesBatchDeletionsResource(client)
        self.batch_Deletions = self.batch_deletions
        self.export = AdminTrustedDevicesExportResource(client)
        self.import_template = AdminTrustedDevicesImportTemplateResource(client)
        self.import_Template = self.import_template
        self.imports = AdminTrustedDevicesImportsResource(client)
        self.trusted_state = AdminTrustedDevicesTrustedStateResource(client)
        self.trusted_State = self.trusted_state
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
        self.trusted_devices = AdminTrustedDeviceRequestsTrustedDevicesResource(client)
        self.trusted_Devices = self.trusted_devices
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
    def retrieve(self, resource_Id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminSkillsRetrieveResponse]:
        return self._client.request('openAPIGetSkill', {'resourceId': resource_Id}, None, options)
class AdminSkillUploadReviewsDownloadResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, review_Id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminSkillUploadReviewsDownloadRetrieveResponse]:
        return self._client.request('openAPIDownloadSkillUploadReviewPackage', {'reviewId': review_Id}, None, options)
class AdminSkillUploadReviewsContentResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, review_Id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminSkillUploadReviewsContentRetrieveResponse]:
        return self._client.request('openAPIGetSkillUploadReviewContent', {'reviewId': review_Id}, None, options)
class AdminSkillUploadReviewsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.content = AdminSkillUploadReviewsContentResource(client)
        self.download = AdminSkillUploadReviewsDownloadResource(client)
    def list(self, params: models.AdminSkillUploadReviewsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminSkillUploadReviewsListResponse]:
        return self._client.request('openAPIListSkillUploadReviews', {}, params, options)
    def iterate(self, params: models.AdminSkillUploadReviewsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListSkillUploadReviews', {}, params, options)
    def decision(self, review_Id: str | int, params: models.AdminSkillUploadReviewsDecisionParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminSkillUploadReviewsDecisionResponse]:
        return self._client.request('openAPIDecideSkillUploadReview', {'reviewId': review_Id}, params, options)
    def retrieve(self, review_Id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminSkillUploadReviewsRetrieveResponse]:
        return self._client.request('openAPIGetSkillUploadReview', {'reviewId': review_Id}, None, options)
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
        self.web_plugin_bundle_upload_sessions = AdminPersonalizationPolicyGroupsWebPluginBundleUploadSessionsResource(client)
        self.web_Plugin_Bundle_Upload_Sessions = self.web_plugin_bundle_upload_sessions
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
        self.input_placeholder = AdminPersonalizationConfigsInputPlaceholderResource(client)
        self.input_Placeholder = self.input_placeholder
        self.login = AdminPersonalizationConfigsLoginResource(client)
class AdminPersonalizationResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.configs = AdminPersonalizationConfigsResource(client)
        self.login_background_upload_sessions = AdminPersonalizationLoginBackgroundUploadSessionsResource(client)
        self.login_Background_Upload_Sessions = self.login_background_upload_sessions
        self.policy_group_matches = AdminPersonalizationPolicyGroupMatchesResource(client)
        self.policy_Group_Matches = self.policy_group_matches
        self.policy_groups = AdminPersonalizationPolicyGroupsResource(client)
        self.policy_Groups = self.policy_groups
class AdminOrganizationAccessDomainResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, *, options: RequestOptions | None = None) -> Response[models.AdminOrganizationAccessDomainRetrieveResponse]:
        return self._client.request('openAPIGetOrganizationAccessDomain', {}, None, options)
class AdminOrganizationResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.access_domain = AdminOrganizationAccessDomainResource(client)
        self.access_Domain = self.access_domain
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
        self.connection_tests = AdminModelsConnectionTestsResource(client)
        self.connection_Tests = self.connection_tests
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
class AdminManagedAgentsPublishRequestsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, id: str | int, params: models.AdminManagedAgentsPublishRequestsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedAgentsPublishRequestsCreateResponse]:
        return self._client.request('openAPIRequestManagedAgentPublish', {'id': id}, params, options)
class AdminManagedAgentsRollbackRequestsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, id: str | int, params: models.AdminManagedAgentsRollbackRequestsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedAgentsRollbackRequestsCreateResponse]:
        return self._client.request('openAPIRequestManagedAgentRollback', {'id': id}, params, options)
class AdminManagedAgentsReleaseRequestsWithdrawalsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, id: str | int, request_id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminManagedAgentsReleaseRequestsWithdrawalsCreateResponse]:
        return self._client.request('openAPIWithdrawManagedAgentRelease', {'id': id, 'request_id': request_id}, None, options)
class AdminManagedAgentsReleaseRequestsDecisionsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def create(self, id: str | int, request_id: str | int, params: models.AdminManagedAgentsReleaseRequestsDecisionsCreateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminManagedAgentsReleaseRequestsDecisionsCreateResponse]:
        return self._client.request('openAPIReviewManagedAgentRelease', {'id': id, 'request_id': request_id}, params, options)
class AdminManagedAgentsReleaseRequestsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.decisions = AdminManagedAgentsReleaseRequestsDecisionsResource(client)
        self.withdrawals = AdminManagedAgentsReleaseRequestsWithdrawalsResource(client)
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
        self.offline_requests = AdminManagedAgentsOfflineRequestsResource(client)
        self.offline_Requests = self.offline_requests
        self.release_requests = AdminManagedAgentsReleaseRequestsResource(client)
        self.release_Requests = self.release_requests
        self.rollback_requests = AdminManagedAgentsRollbackRequestsResource(client)
        self.rollback_Requests = self.rollback_requests
        self.publish_requests = AdminManagedAgentsPublishRequestsResource(client)
        self.publish_Requests = self.publish_requests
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
    def retrieve(self, user_id: str | int, params: models.AdminIndividualQuotaConfigsRetrieveParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminIndividualQuotaConfigsRetrieveResponse]:
        return self._client.request('openAPIGetIndividualQuota', {'user_id': user_id}, params, options)
    def update(self, user_id: str | int, params: models.AdminIndividualQuotaConfigsUpdateParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminIndividualQuotaConfigsUpdateResponse]:
        return self._client.request('openAPIUpdateIndividualQuota', {'user_id': user_id}, params, options)
    def delete(self, user_id: str | int, params: models.AdminIndividualQuotaConfigsDeleteParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminIndividualQuotaConfigsDeleteResponse]:
        return self._client.request('openAPIDeleteIndividualQuota', {'user_id': user_id}, params, options)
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
        self.execution_users = AdminForceLogoutTasksExecutionUsersResource(client)
        self.execution_Users = self.execution_users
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
    def retrieve(self, resource_Id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminExpertSuitesRetrieveResponse]:
        return self._client.request('openAPIGetExpertSuite', {'resourceId': resource_Id}, None, options)
class AdminExpertSuiteUploadReviewsDownloadResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, review_Id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminExpertSuiteUploadReviewsDownloadRetrieveResponse]:
        return self._client.request('openAPIDownloadExpertSuiteUploadReviewPackage', {'reviewId': review_Id}, None, options)
class AdminExpertSuiteUploadReviewsContentResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, review_Id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminExpertSuiteUploadReviewsContentRetrieveResponse]:
        return self._client.request('openAPIGetExpertSuiteUploadReviewContent', {'reviewId': review_Id}, None, options)
class AdminExpertSuiteUploadReviewsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.content = AdminExpertSuiteUploadReviewsContentResource(client)
        self.download = AdminExpertSuiteUploadReviewsDownloadResource(client)
    def list(self, params: models.AdminExpertSuiteUploadReviewsListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminExpertSuiteUploadReviewsListResponse]:
        return self._client.request('openAPIListExpertSuiteUploadReviews', {}, params, options)
    def iterate(self, params: models.AdminExpertSuiteUploadReviewsListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListExpertSuiteUploadReviews', {}, params, options)
    def decision(self, review_Id: str | int, params: models.AdminExpertSuiteUploadReviewsDecisionParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminExpertSuiteUploadReviewsDecisionResponse]:
        return self._client.request('openAPIDecideExpertSuiteUploadReview', {'reviewId': review_Id}, params, options)
    def retrieve(self, review_Id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminExpertSuiteUploadReviewsRetrieveResponse]:
        return self._client.request('openAPIGetExpertSuiteUploadReview', {'reviewId': review_Id}, None, options)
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
        self.daily_trend = AdminAnalyticsUsageMembersDailyTrendResource(client)
        self.daily_Trend = self.daily_trend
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
        self.latest_ds = AdminAnalyticsUsageLatestDsResource(client)
        self.latest_Ds = self.latest_ds
        self.member_export = AdminAnalyticsUsageMemberExportResource(client)
        self.member_Export = self.member_export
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
        self.latest_ds = AdminAnalyticsDashboardLatestDsResource(client)
        self.latest_Ds = self.latest_ds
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
class AdminAdminRolesUserScopeUsersResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, role_Id: str | int, params: models.AdminAdminRolesUserScopeUsersListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminAdminRolesUserScopeUsersListResponse]:
        return self._client.request('openAPIListAdminRoleScopeUsers', {'roleId': role_Id}, params, options)
    def iterate(self, role_Id: str | int, params: models.AdminAdminRolesUserScopeUsersListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListAdminRoleScopeUsers', {'roleId': role_Id}, params, options)
class AdminAdminRolesUserScopeResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.users = AdminAdminRolesUserScopeUsersResource(client)
    def retrieve(self, role_Id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminAdminRolesUserScopeRetrieveResponse]:
        return self._client.request('openAPIGetAdminRoleUserScope', {'roleId': role_Id}, None, options)
class AdminAdminRolesPermissionsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def retrieve(self, role_Id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminAdminRolesPermissionsRetrieveResponse]:
        return self._client.request('openAPIGetAdminRolePermissions', {'roleId': role_Id}, None, options)
class AdminAdminRolesMembersResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, role_Id: str | int, params: models.AdminAdminRolesMembersListParams | None = None, *, options: RequestOptions | None = None) -> Response[models.AdminAdminRolesMembersListResponse]:
        return self._client.request('openAPIListAdminRoleMembers', {'roleId': role_Id}, params, options)
    def iterate(self, role_Id: str | int, params: models.AdminAdminRolesMembersListParams | None = None, *, options: RequestOptions | None = None):
        return self._client.iterate('openAPIListAdminRoleMembers', {'roleId': role_Id}, params, options)
class AdminAdminRolesResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.members = AdminAdminRolesMembersResource(client)
        self.permissions = AdminAdminRolesPermissionsResource(client)
        self.user_scope = AdminAdminRolesUserScopeResource(client)
        self.user_Scope = self.user_scope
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
    def retrieve(self, role_Id: str | int, *, options: RequestOptions | None = None) -> Response[models.AdminAdminRolesRetrieveResponse]:
        return self._client.request('openAPIGetAdminRole', {'roleId': role_Id}, None, options)
class AdminAdminMenuPermissionsResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
    def list(self, *, options: RequestOptions | None = None) -> Response[models.AdminAdminMenuPermissionsListResponse]:
        return self._client.request('openAPIListAdminMenuPermissions', {}, None, options)
class AdminResource(Resource):
    def __init__(self, client: Client):
        super().__init__(client)
        self.admin_menu_permissions = AdminAdminMenuPermissionsResource(client)
        self.admin_Menu_Permissions = self.admin_menu_permissions
        self.admin_roles = AdminAdminRolesResource(client)
        self.admin_Roles = self.admin_roles
        self.ai_logs = AdminAiLogsResource(client)
        self.ai_Logs = self.ai_logs
        self.analytics = AdminAnalyticsResource(client)
        self.app_user_tokens = AdminAppUserTokensResource(client)
        self.app_User_Tokens = self.app_user_tokens
        self.audit_logs = AdminAuditLogsResource(client)
        self.audit_Logs = self.audit_logs
        self.client_app_versions = AdminClientAppVersionsResource(client)
        self.client_App_Versions = self.client_app_versions
        self.client_downloads = AdminClientDownloadsResource(client)
        self.client_Downloads = self.client_downloads
        self.client_feedback = AdminClientFeedbackResource(client)
        self.client_Feedback = self.client_feedback
        self.connector_access_policy = AdminConnectorAccessPolicyResource(client)
        self.connector_Access_Policy = self.connector_access_policy
        self.connector_categories = AdminConnectorCategoriesResource(client)
        self.connector_Categories = self.connector_categories
        self.connector_policies = AdminConnectorPoliciesResource(client)
        self.connector_Policies = self.connector_policies
        self.connectors = AdminConnectorsResource(client)
        self.departments = AdminDepartmentsResource(client)
        self.directory_sync = AdminDirectorySyncResource(client)
        self.directory_Sync = self.directory_sync
        self.environment_packages = AdminEnvironmentPackagesResource(client)
        self.environment_Packages = self.environment_packages
        self.environment_variables = AdminEnvironmentVariablesResource(client)
        self.environment_Variables = self.environment_variables
        self.expert_suite_categories = AdminExpertSuiteCategoriesResource(client)
        self.expert_Suite_Categories = self.expert_suite_categories
        self.expert_suite_policies = AdminExpertSuitePoliciesResource(client)
        self.expert_Suite_Policies = self.expert_suite_policies
        self.expert_suite_upload_reviews = AdminExpertSuiteUploadReviewsResource(client)
        self.expert_Suite_Upload_Reviews = self.expert_suite_upload_reviews
        self.expert_suites = AdminExpertSuitesResource(client)
        self.expert_Suites = self.expert_suites
        self.force_logout_tasks = AdminForceLogoutTasksResource(client)
        self.force_Logout_Tasks = self.force_logout_tasks
        self.hook_policies = AdminHookPoliciesResource(client)
        self.hook_Policies = self.hook_policies
        self.im_channels = AdminImChannelsResource(client)
        self.im_Channels = self.im_channels
        self.individual_quota_configs = AdminIndividualQuotaConfigsResource(client)
        self.individual_Quota_Configs = self.individual_quota_configs
        self.join_requests = AdminJoinRequestsResource(client)
        self.join_Requests = self.join_requests
        self.mail_servers = AdminMailServersResource(client)
        self.mail_Servers = self.mail_servers
        self.mail_templates = AdminMailTemplatesResource(client)
        self.mail_Templates = self.mail_templates
        self.mail_tests = AdminMailTestsResource(client)
        self.mail_Tests = self.mail_tests
        self.managed_agent_policies = AdminManagedAgentPoliciesResource(client)
        self.managed_Agent_Policies = self.managed_agent_policies
        self.managed_agents = AdminManagedAgentsResource(client)
        self.managed_Agents = self.managed_agents
        self.metering_policy = AdminMeteringPolicyResource(client)
        self.metering_Policy = self.metering_policy
        self.model_policies = AdminModelPoliciesResource(client)
        self.model_Policies = self.model_policies
        self.models = AdminModelsResource(client)
        self.network_ranges = AdminNetworkRangesResource(client)
        self.network_Ranges = self.network_ranges
        self.open_platform = AdminOpenPlatformResource(client)
        self.open_Platform = self.open_platform
        self.organization = AdminOrganizationResource(client)
        self.personalization = AdminPersonalizationResource(client)
        self.policy_delivery_configs = AdminPolicyDeliveryConfigsResource(client)
        self.policy_Delivery_Configs = self.policy_delivery_configs
        self.quota_balance = AdminQuotaBalanceResource(client)
        self.quota_Balance = self.quota_balance
        self.quota_policies = AdminQuotaPoliciesResource(client)
        self.quota_Policies = self.quota_policies
        self.resolved_user_quota_queries = AdminResolvedUserQuotaQueriesResource(client)
        self.resolved_User_Quota_Queries = self.resolved_user_quota_queries
        self.resource_uploads = AdminResourceUploadsResource(client)
        self.resource_Uploads = self.resource_uploads
        self.seat_requests = AdminSeatRequestsResource(client)
        self.seat_Requests = self.seat_requests
        self.seats = AdminSeatsResource(client)
        self.sensitive_word_libraries = AdminSensitiveWordLibrariesResource(client)
        self.sensitive_Word_Libraries = self.sensitive_word_libraries
        self.skill_categories = AdminSkillCategoriesResource(client)
        self.skill_Categories = self.skill_categories
        self.skill_policies = AdminSkillPoliciesResource(client)
        self.skill_Policies = self.skill_policies
        self.skill_upload_reviews = AdminSkillUploadReviewsResource(client)
        self.skill_Upload_Reviews = self.skill_upload_reviews
        self.skills = AdminSkillsResource(client)
        self.trusted_device_policies = AdminTrustedDevicePoliciesResource(client)
        self.trusted_Device_Policies = self.trusted_device_policies
        self.trusted_device_requests = AdminTrustedDeviceRequestsResource(client)
        self.trusted_Device_Requests = self.trusted_device_requests
        self.trusted_devices = AdminTrustedDevicesResource(client)
        self.trusted_Devices = self.trusted_devices
        self.user_groups = AdminUserGroupsResource(client)
        self.user_Groups = self.user_groups
        self.user_logs = AdminUserLogsResource(client)
        self.user_Logs = self.user_logs
        self.users = AdminUsersResource(client)
        self.managed_agent_release_requests = AdminManagedAgentReleaseRequestsResource(client)
        self.managed_Agent_Release_Requests = self.managed_agent_release_requests
        self.connector_upload_reviews = AdminConnectorUploadReviewsResource(client)
        self.connector_Upload_Reviews = self.connector_upload_reviews
        self.managed_environments = AdminManagedEnvironmentsResource(client)
        self.managed_Environments = self.managed_environments
        self.expert_suite_packages = AdminExpertSuitePackagesResource(client)
        self.expert_Suite_Packages = self.expert_suite_packages
        self.managed_agent_feature_policies = AdminManagedAgentFeaturePoliciesResource(client)
        self.managed_Agent_Feature_Policies = self.managed_agent_feature_policies
        self.managed_agent_template_reviews = AdminManagedAgentTemplateReviewsResource(client)
        self.managed_Agent_Template_Reviews = self.managed_agent_template_reviews
        self.managed_agent_templates = AdminManagedAgentTemplatesResource(client)
        self.managed_Agent_Templates = self.managed_agent_templates
        self.markets = AdminMarketsResource(client)
        self.metering_sources = AdminMeteringSourcesResource(client)
        self.metering_Sources = self.metering_sources
        self.pages = AdminPagesResource(client)
        self.publication_policies = AdminPublicationPoliciesResource(client)
        self.publication_Policies = self.publication_policies
        self.publication_policy_matches = AdminPublicationPolicyMatchesResource(client)
        self.publication_Policy_Matches = self.publication_policy_matches
        self.publication_requests = AdminPublicationRequestsResource(client)
        self.publication_Requests = self.publication_requests
        self.quota = AdminQuotaResource(client)
        self.session_traces = AdminSessionTracesResource(client)
        self.session_Traces = self.session_traces
        self.skill_packages = AdminSkillPackagesResource(client)
        self.skill_Packages = self.skill_packages
        self.space_policy_groups = AdminSpacePolicyGroupsResource(client)
        self.space_Policy_Groups = self.space_policy_groups
        self.space_policy_matches = AdminSpacePolicyMatchesResource(client)
        self.space_Policy_Matches = self.space_policy_matches
        self.spaces = AdminSpacesResource(client)
        self.web_access = AdminWebAccessResource(client)
        self.web_Access = self.web_access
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
