// Wallet list and QR code (WalletConnect). Loaded by /connect only when the client presses "Other wallets".
import { EthereumProvider } from '@walletconnect/ethereum-provider';
export async function open(projectId, name) {
  const p = await EthereumProvider.init({
    projectId, optionalChains: [42161], showQrModal: true, disableProviderPing: true, telemetryEnabled: false,
    optionalMethods: ['eth_signTypedData_v4'], optionalEvents: ['chainChanged', 'accountsChanged'],
    metadata: { name, description: name, url: location.origin, icons: [location.origin + '/logo.png'] },
    qrModalOptions: { themeMode: 'dark', themeVariables: { '--w3m-accent': '#79b8b8', '--w3m-font-family': 'Inter, sans-serif', '--w3m-border-radius-master': '1px' } }
  });
  if (p.session) { try { await p.disconnect(); } catch (_) {} }          // always start from a fresh choice of wallet
  await p.connect();
  const ns = p.session?.namespaces?.eip155;
  const acc = (ns?.accounts || []).map(a => a.split(':')).find(a => a[1] === '42161');
  if (!acc) { try { await p.disconnect(); } catch (_) {} throw new Error('WC_NO_ARBITRUM'); }
  if (!(ns.methods || []).includes('eth_signTypedData_v4')) { try { await p.disconnect(); } catch (_) {} throw new Error('WC_NO_SIGN'); }
  return {
    isWC: true,
    end: () => p.disconnect().catch(() => {}),
    async request({ method, params }) {
      if (method === 'eth_requestAccounts') return [acc[2]];
      if (method === 'eth_chainId') return '0xa4b1';
      if (method === 'wallet_switchEthereumChain') return null;
      try { return await p.request({ method, params }); }
      catch (e) { if ((e?.code >= 5000 && e.code < 5003) || /reject|denied|cancel/i.test(e?.message || '')) throw Object.assign(new Error('rejected'), { code: 4001 }); throw e; }
    }
  };
}
